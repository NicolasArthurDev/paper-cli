from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from langchain_core.messages import BaseMessage

from src.services.llm import LLMService

from .base_node import BaseNode
from .update import Update

S = TypeVar("S")


class BaseAINode(BaseNode[S], ABC, Generic[S]):
    """
    Node base para nós que usam LLM.
    """

    def __init__(self, llm_service: LLMService):
        self.llm_service = llm_service

    @abstractmethod
    def build_context(self, state: S) -> list[BaseMessage]:
        raise NotImplementedError

    @abstractmethod
    def parse_output(self, raw: Any, state: S) -> Update:
        raise NotImplementedError

    def _invoke(self, payload: list[BaseMessage], **kwargs) -> Any:
        return self.llm_service.invoke(payload, **kwargs)

    async def _ainvoke(self, payload: list[BaseMessage], **kwargs) -> Any:
        return await self.llm_service.ainvoke(payload, **kwargs)
