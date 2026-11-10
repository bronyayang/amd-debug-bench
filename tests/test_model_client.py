import io
import json
import unittest
from unittest.mock import patch

from gateway_sweep import model_route, model_slug
from model_client import ChatClient, ModelError


class ClientTests(unittest.TestCase):
    def reply(self, client, body):
        with patch('model_client.urllib.request.build_opener') as opener:
            opener.return_value.open.return_value = io.BytesIO(json.dumps(body).encode())
            result = client.complete([{'role': 'user', 'content': 'task'}], 256)
            request = opener.return_value.open.call_args.args[0]
            return result, json.loads(request.data), request

    def test_chat_uses_gateway_header_without_putting_key_in_payload(self):
        with patch.dict('os.environ', {'TEST_BENCH_KEY': 'fake-test-key'}):
            client = ChatClient('https://example.org/api/v1', 'model', 'TEST_BENCH_KEY',
                                auth_header='Ocp-Apim-Subscription-Key', auth_prefix='')
        result, payload, request = self.reply(client, {
            'choices': [{'message': {'content': 'source'}, 'finish_reason': 'stop'}],
            'usage': {'prompt_tokens': 40, 'completion_tokens': 25}})
        self.assertEqual(request.headers['Ocp-apim-subscription-key'], 'fake-test-key')
        self.assertNotIn('fake-test-key', json.dumps(payload))
        self.assertEqual(payload['max_completion_tokens'], 256)
        self.assertEqual(result['usage']['completion_tokens'], 25)

    def test_responses_collects_text_and_counts_reasoning_in_output_tokens(self):
        client = ChatClient('https://example.org/openai', 'model', protocol='responses')
        result, payload, request = self.reply(client, {
            'status': 'completed', 'output': [
                {'type': 'reasoning', 'summary': []},
                {'type': 'message', 'content': [{'type': 'output_text', 'text': 'source'}]}],
            'usage': {'input_tokens': 80, 'output_tokens': 100,
                      'output_tokens_details': {'reasoning_tokens': 60}}})
        self.assertEqual(request.full_url, 'https://example.org/openai/responses')
        self.assertEqual(payload['max_output_tokens'], 256)
        self.assertFalse(payload['store'])
        self.assertEqual(result['content'], 'source')
        self.assertEqual(result['usage'], {'prompt_tokens': 80, 'completion_tokens': 100})

    def test_missing_token_usage_is_unknown_not_zero(self):
        result, _, _ = self.reply(ChatClient('https://example.org/v1', 'model'), {
            'choices': [{'message': {'content': 'source'}, 'finish_reason': 'stop'}]})
        self.assertIsNone(result['usage']['prompt_tokens'])

    def test_anthropic_moves_system_prompt_and_includes_cached_input_tokens(self):
        client = ChatClient('https://example.org/Anthropic/v1', 'Claude-Sonnet-4-6', protocol='anthropic')
        with patch('model_client.urllib.request.build_opener') as opener:
            opener.return_value.open.return_value = io.BytesIO(json.dumps({
                'content': [{'type': 'text', 'text': 'source'}], 'stop_reason': 'end_turn',
                'usage': {'input_tokens': 10, 'cache_read_input_tokens': 20,
                          'cache_creation_input_tokens': 30, 'output_tokens': 40}}).encode())
            result = client.complete([{'role': 'system', 'content': 'instructions'},
                                      {'role': 'user', 'content': 'task'}], 256)
            request = opener.return_value.open.call_args.args[0]
            payload = json.loads(request.data)
        self.assertEqual(payload['system'], 'instructions')
        self.assertEqual([m['role'] for m in payload['messages']], ['user'])
        self.assertEqual(payload['max_tokens'], 256)
        self.assertEqual(result['usage']['prompt_tokens'], 60)
        self.assertEqual(result['usage']['completion_tokens'], 40)

    def test_invalid_provider_response_fails_explicitly(self):
        with self.assertRaises(ModelError):
            self.reply(ChatClient('https://example.org/v1', 'model'), {'choices': []})

    def test_gemini_stream_collects_code_and_counts_thinking(self):
        chunks = [
            {'choices': [{'index': 0, 'delta': {'content': 'part one '}, 'finish_reason': None}]},
            {'choices': [{'index': 0, 'delta': {'content': 'part two'}, 'finish_reason': 'stop'}],
             'usage': {'prompt_tokens': 7, 'completion_tokens': 8,
                       'candidatesTokenCount': 8, 'thoughtsTokenCount': 20}}]
        events = ''.join('data: '+json.dumps(c)+'\n\n' for c in chunks)+'data: [DONE]\n\n'
        client = ChatClient('https://example.org/v1', 'gemini', protocol='chat_stream')
        with patch('model_client.urllib.request.build_opener') as opener:
            opener.return_value.open.return_value = io.BytesIO(events.encode())
            result = client.complete([{'role': 'user', 'content': 'task'}], 256)
        self.assertEqual(result['content'], 'part one part two')
        self.assertEqual(result['usage']['completion_tokens'], 28)

    def test_incomplete_stream_is_not_accepted(self):
        client = ChatClient('https://example.org/v1', 'gemini', protocol='chat_stream')
        with patch('model_client.urllib.request.build_opener') as opener:
            opener.return_value.open.return_value = io.BytesIO(b'data: {"choices": []}\n\n')
            with self.assertRaises(ModelError):
                client.complete([{'role': 'user', 'content': 'task'}], 256)

    def test_catalog_routes_use_advertised_capabilities(self):
        self.assertEqual(model_route({'capabilities': {'chat': True}}, 'https://example.org'),
                         ('https://example.org/api/v1', 'chat'))
        self.assertEqual(model_route({'capabilities': {'responses': True}}, 'https://example.org'),
                         ('https://example.org/openai', 'responses'))
        self.assertIsNone(model_route({'capabilities': {'embedding': True}}, 'https://example.org'))
        self.assertNotEqual(model_slug('a/b'), model_slug('a-b'))


if __name__ == '__main__':
    unittest.main()
