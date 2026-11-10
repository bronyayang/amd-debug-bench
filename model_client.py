"""Small text-generation client; credentials stay in the environment."""
import json
import os
import urllib.error
import urllib.parse
import urllib.request


class ModelError(RuntimeError):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def read_chat_stream(response):
    content, usage, model, request_id, finish = [], {}, None, None, None
    done = False
    for line in response:
        text = line.decode('utf-8').strip()
        if not text.startswith('data:'):
            continue
        data = text[5:].strip()
        if data == '[DONE]':
            done = True
            break
        chunk = json.loads(data)
        if 'error' in chunk:
            raise ModelError('Model stream reported a provider error.')
        model, request_id = chunk.get('model', model), chunk.get('id', request_id)
        usage = chunk.get('usage') or usage
        for choice in chunk.get('choices', []):
            if choice.get('index', 0) != 0:
                continue
            delta = choice.get('delta', {}).get('content')
            if delta:
                content.append(delta)
            finish = choice.get('finish_reason') or finish
    if not done or finish is None:
        raise ModelError('Model stream ended before a completed response.')
    return {'model': model, 'id': request_id, 'usage': usage,
            'choices': [{'message': {'content': ''.join(content)}, 'finish_reason': finish}]}


class ChatClient:
    def __init__(self, base_url, model, key_env='BENCH_API_KEY', timeout=120,
                 temperature=None, reasoning_effort=None, token_parameter='max_completion_tokens',
                 protocol='chat', auth_header='Authorization', auth_prefix='Bearer ', api_version=None):
        parsed = urllib.parse.urlsplit(base_url)
        if parsed.scheme not in ('http', 'https') or not parsed.netloc:
            raise ValueError('Provide an http(s) API base URL, normally ending in /v1.')
        if parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError('The API URL must not contain credentials, a query, or a fragment.')
        self.key = os.environ.get(key_env, '')
        if parsed.scheme != 'https' and parsed.hostname not in ('localhost', '127.0.0.1', '::1'):
            raise ValueError('Use HTTPS or a localhost SSH tunnel for the model endpoint.')
        if token_parameter not in ('max_completion_tokens', 'max_tokens'):
            raise ValueError('Unsupported output-token parameter.')
        if protocol not in ('chat', 'chat_stream', 'responses', 'anthropic'):
            raise ValueError('Protocol must be chat, chat_stream, responses, or anthropic.')
        if not auth_header or any(c in auth_header+auth_prefix for c in '\r\n'):
            raise ValueError('Invalid authentication header.')
        self.protocol = protocol
        self.auth_header, self.auth_prefix = auth_header, auth_prefix
        self.url = base_url.rstrip('/') + {'responses': '/responses', 'chat': '/chat/completions',
                                          'chat_stream': '/chat/completions',
                                          'anthropic': '/messages'}[protocol]
        if api_version:
            self.url += '?' + urllib.parse.urlencode({'api-version': api_version})
        self.model = model
        self.timeout = timeout
        self.temperature = temperature
        self.reasoning_effort = reasoning_effort
        self.token_parameter = token_parameter

    def complete(self, messages, max_tokens):
        if self.protocol == 'anthropic':
            payload = {'model': self.model, 'messages': [m for m in messages if m['role'] != 'system'],
                       'system': '\n\n'.join(m['content'] for m in messages if m['role'] == 'system'),
                       'max_tokens': max_tokens, 'stream': False}
        elif self.protocol == 'responses':
            payload = {'model': self.model, 'input': messages, 'max_output_tokens': max_tokens,
                       'store': False, 'stream': False}
        else:
            payload = {'model': self.model, 'messages': messages,
                       self.token_parameter: max_tokens, 'stream': self.protocol == 'chat_stream'}
        if self.temperature is not None:
            payload['temperature'] = self.temperature
        if self.reasoning_effort is not None:
            if self.protocol == 'anthropic':
                raise ValueError('This adapter leaves native Anthropic thinking settings at their defaults.')
            if self.protocol == 'responses':
                payload['reasoning'] = {'effort': self.reasoning_effort}
            else:
                payload['reasoning_effort'] = self.reasoning_effort
        headers = {'Content-Type': 'application/json'}
        if self.protocol == 'chat_stream':
            headers['Accept'] = 'text/event-stream'
        if self.protocol == 'anthropic':
            headers['anthropic-version'] = '2023-06-01'
        if self.key:
            headers[self.auth_header] = self.auth_prefix + self.key
        request = urllib.request.Request(self.url, json.dumps(payload).encode(), headers)
        try:
            with urllib.request.build_opener(NoRedirect).open(request, timeout=self.timeout) as response:
                raw = read_chat_stream(response) if self.protocol == 'chat_stream' else json.load(response)
        except urllib.error.HTTPError as exc:
            # Do not log provider bodies: gateways can echo authorization headers.
            raise ModelError(f'Model endpoint returned HTTP {exc.code}.') from None
        except (OSError, ValueError) as exc:
            raise ModelError(f'Model request failed ({type(exc).__name__}).') from None
        try:
            if self.protocol == 'anthropic':
                content = '\n'.join(part['text'] for part in raw['content'] if part.get('type') == 'text')
                finish_reason = raw.get('stop_reason')
                token_fields = ('input_tokens', 'output_tokens')
            elif self.protocol == 'responses':
                content = '\n'.join(part['text'] for item in raw['output']
                                    if item.get('type') == 'message'
                                    for part in item.get('content', []) if part.get('type') == 'output_text')
                finish_reason = raw.get('status')
                token_fields = ('input_tokens', 'output_tokens')
            else:
                choice = raw['choices'][0]
                content = choice['message'].get('content') or ''
                finish_reason = choice.get('finish_reason')
                token_fields = ('prompt_tokens', 'completion_tokens')
            if not isinstance(content, str):
                raise ValueError('Expected text')
            usage = raw.get('usage') or {}
            counts = {}
            for name, field in zip(('prompt_tokens', 'completion_tokens'), token_fields):
                value = usage.get(field)
                counts[name] = value if type(value) is int and value >= 0 else None
            if self.protocol == 'anthropic' and counts['prompt_tokens'] is not None:
                counts['prompt_tokens'] += usage.get('cache_creation_input_tokens', 0) + usage.get('cache_read_input_tokens', 0)
            if 'thoughtsTokenCount' in usage and 'candidatesTokenCount' in usage:
                # Gateway's normalized completion_tokens omits Gemini thinking;
                # use the native counters so reasoning is included consistently.
                counts['completion_tokens'] = usage['candidatesTokenCount'] + usage['thoughtsTokenCount']
            return {'content': content, 'usage': counts,
                    'finish_reason': finish_reason, 'provider_usage': usage,
                    'model': raw.get('model', self.model),
                    'id': raw.get('id'), 'system_fingerprint': raw.get('system_fingerprint')}
        except (KeyError, IndexError, TypeError, ValueError):
            raise ModelError('Model endpoint returned an invalid Chat Completions response.') from None
