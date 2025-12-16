from abc import ABC, abstractmethod

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage


class LLMModel(ABC):
    @abstractmethod
    def get_model(self) -> BaseChatModel:
        pass

    @abstractmethod
    def invoke(self, message: str | list[BaseMessage]) -> AIMessage:
        pass

    @abstractmethod
    async def ainvoke(self, message: str | list[BaseMessage]) -> AIMessage:
        pass

    def invoke_for_state(self, messages: list[BaseMessage]) -> dict:
        response = self.invoke(messages)
        return {"messages": [response]}

    async def ainvoke_for_state(self, messages: list[BaseMessage]) -> dict:
        response = await self.ainvoke(messages)
        return {"messages": [response]}
