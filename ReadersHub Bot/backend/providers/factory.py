from backend.config import settings
from backend.providers.base import LLMProvider
from backend.providers.gemini import GeminiProvider
from backend.providers.ollama import OllamaProvider


def create_llm_provider() -> LLMProvider:
    provider = settings.llm_provider.lower().strip()

    if provider == "ollama":
        return OllamaProvider()
    if provider == "gemini":
        return GeminiProvider()

    raise ValueError(f"Unsupported LLM provider: {settings.llm_provider}")
