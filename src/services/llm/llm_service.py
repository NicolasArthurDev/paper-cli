from typing import Any

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage

from .llm_factory import LLMFactory
from .llm_model import LLMModel


class LLMService:
    def __init__(self, provider: LLMModel):
        self.provider = provider

    @classmethod
    def from_provider(
        cls,
        provider_name: str,
        model: str | None = None,
        temperature: float = 0.7,
        **kwargs: Any,
    ) -> "LLMService":
        llm_model = LLMFactory.create_model(
            provider_name, model, temperature, **kwargs
        )
        return cls(llm_model)

    def get_model(self) -> BaseChatModel:
        return self.provider.get_model()

    def invoke(self, message: str | list[BaseMessage]) -> AIMessage:
        return self.provider.invoke(message)

    async def ainvoke(self, message: str | list[BaseMessage]) -> AIMessage:
        return await self.provider.ainvoke(message)

    def invoke_for_state(self, messages: list[BaseMessage]) -> dict:
        return self.provider.invoke_for_state(messages)

    async def ainvoke_for_state(self, messages: list[BaseMessage]) -> dict:
        return await self.provider.ainvoke_for_state(messages)
