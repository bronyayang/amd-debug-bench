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

    def test_invalid_provider_response_fails_explicitly(self):
        with self.assertRaises(ModelError):
            self.reply(ChatClient('https://example.org/v1', 'model'), {'choices': []})

    def test_catalog_routes_use_advertised_capabilities(self):
        self.assertEqual(model_route({'capabilities': {'chat': True}}, 'https://example.org'),
                         ('https://example.org/api/v1', 'chat'))
        self.assertEqual(model_route({'capabilities': {'responses': True}}, 'https://example.org'),
                         ('https://example.org/openai', 'responses'))
        self.assertIsNone(model_route({'capabilities': {'embedding': True}}, 'https://example.org'))
        self.assertNotEqual(model_slug('a/b'), model_slug('a-b'))


if __name__ == '__main__':
    unittest.main()
