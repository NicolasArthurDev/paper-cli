from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from langchain_core.messages import BaseMessage
from langchain_core.runnables import Runnable

from .base_node import BaseNode
from .update import Update

S = TypeVar("S")


class BaseAINode(BaseNode[S], ABC, Generic[S]):
    """
    Node base para nós que usam LLM.
    """

    def __init__(self, model: Runnable[dict[str, Any], Any]):
        self.model = model

    @abstractmethod
    def build_context(self, state: S) -> list[BaseMessage]:
        raise NotImplementedError

    @abstractmethod
    def parse_output(self, raw: Any, state: S) -> Update:
        raise NotImplementedError

    def _invoke(self, payload: list[BaseMessage], **kwargs) -> Any:
        return self.model.invoke({"messages": payload}, **kwargs)

    async def _ainvoke(self, payload: list[BaseMessage], **kwargs) -> Any:
        return await self.model.ainvoke({"messages": payload}, **kwargs)
