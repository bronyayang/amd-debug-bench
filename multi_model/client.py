"""Gateway routing for the expansion; historical experiment clients stay frozen."""
from gateway_sweep import model_route
from model_client import ChatClient

GATEWAY = 'https://llm-api.amd.com'


def route(model):
    if model.get('owned_by', '').endswith('-Anthropic'):
        return GATEWAY + '/Anthropic/v1', 'anthropic'
    base, protocol = model_route(model, GATEWAY)
    if model['id'] == 'Qwen3.8-Flash-Next':
        protocol = 'chat_stream'
    return base, protocol


def client(model):
    base, protocol = route(model)
    parameter = ('max_tokens' if protocol == 'chat_stream'
                 and model['id'] != 'Qwen3.8-Flash-Next' else 'max_completion_tokens')
    return ChatClient(base, model['id'], 'AMD_LLM_GATEWAY_KEY', timeout=300,
        protocol=protocol, token_parameter=parameter,
        auth_header='Ocp-Apim-Subscription-Key', auth_prefix='')
