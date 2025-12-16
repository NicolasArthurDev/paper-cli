from typing import Any

from .llm_model import LLMModel
from .models import GeminiModel, OllamaModel, OpenAIModel


class LLMFactory:
    _DEFAULTS = {
        "openai": "gpt-5.1",
        "gemini": "gemini-2.5-flash-lite",
        "ollama": "gemma3"
    }

    @staticmethod
    def create_model(
        provider: str,
        model: str | None = None,
        temperature: float = 0.7,
        **kwargs: Any
    ) -> LLMModel:
        provider = provider.lower()
        model = model or LLMFactory._DEFAULTS.get(provider)
        if not model:
            raise ValueError(
                f"Provider '{provider}' não suportado. "
                f"Use: {', '.join(LLMFactory._DEFAULTS.keys())}"
            )
        if provider == "openai":
            return OpenAIModel(model=model, temperature=temperature, **kwargs)

        elif provider == "gemini":
            return GeminiModel(model=model, temperature=temperature, **kwargs)

        elif provider == "ollama":
            return OllamaModel(model=model, temperature=temperature, **kwargs)

        else:
            raise ValueError(
                f"Provider '{provider}' não suportado. "
                f"Use: {', '.join(LLMFactory._DEFAULTS.keys())}"
            )
