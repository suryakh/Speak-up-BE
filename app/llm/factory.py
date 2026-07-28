from app.config import settings
from app.llm.base import BaseLLMClient
from app.llm.anthropic_client import AnthropicClient
from app.llm.gemini_client import GoogleGeminiClient


def get_llm_client() -> BaseLLMClient:
    provider = settings.llm_provider.lower()

    if provider == "gemini":
        return GoogleGeminiClient()

    if provider == "anthropic":
        return AnthropicClient()

    raise ValueError(f"Unsupported LLM provider: {provider}")