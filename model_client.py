"""Small Chat Completions/Responses client; credentials stay in the environment."""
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
        if protocol not in ('chat', 'responses'):
            raise ValueError('Protocol must be chat or responses.')
        if not auth_header or any(c in auth_header+auth_prefix for c in '\r\n'):
            raise ValueError('Invalid authentication header.')
        self.protocol = protocol
        self.auth_header, self.auth_prefix = auth_header, auth_prefix
        self.url = base_url.rstrip('/') + ('/responses' if protocol == 'responses' else '/chat/completions')
        if api_version:
            self.url += '?' + urllib.parse.urlencode({'api-version': api_version})
        self.model = model
        self.timeout = timeout
        self.temperature = temperature
        self.reasoning_effort = reasoning_effort
        self.token_parameter = token_parameter

    def complete(self, messages, max_tokens):
        if self.protocol == 'responses':
            payload = {'model': self.model, 'input': messages, 'max_output_tokens': max_tokens,
                       'store': False, 'stream': False}
        else:
            payload = {'model': self.model, 'messages': messages,
                       self.token_parameter: max_tokens, 'stream': False}
        if self.temperature is not None:
            payload['temperature'] = self.temperature
        if self.reasoning_effort is not None:
            if self.protocol == 'responses':
                payload['reasoning'] = {'effort': self.reasoning_effort}
            else:
                payload['reasoning_effort'] = self.reasoning_effort
        headers = {'Content-Type': 'application/json'}
        if self.key:
            headers[self.auth_header] = self.auth_prefix + self.key
        request = urllib.request.Request(self.url, json.dumps(payload).encode(), headers)
        try:
            with urllib.request.build_opener(NoRedirect).open(request, timeout=self.timeout) as response:
                raw = json.load(response)
        except urllib.error.HTTPError as exc:
            # Do not log provider bodies: gateways can echo authorization headers.
            raise ModelError(f'Model endpoint returned HTTP {exc.code}.') from None
        except (OSError, ValueError) as exc:
            raise ModelError(f'Model request failed ({type(exc).__name__}).') from None
        try:
            if self.protocol == 'responses':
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
            return {'content': content, 'usage': counts,
                    'finish_reason': finish_reason, 'provider_usage': usage,
                    'model': raw.get('model', self.model),
                    'id': raw.get('id'), 'system_fingerprint': raw.get('system_fingerprint')}
        except (KeyError, IndexError, TypeError, ValueError):
            raise ModelError('Model endpoint returned an invalid Chat Completions response.') from None
