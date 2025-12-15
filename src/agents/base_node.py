from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Awaitable
from typing import Generic, TypeVar

from .update import Update

S = TypeVar("S")


class BaseNode(ABC, Generic[S]):
    """Contrato mínimo para qualquer node do domínio."""

    @abstractmethod
    def execute(self, state: S) -> Update | Awaitable[Update]: ...

    def __call__(self, state: S) -> Update | Awaitable[Update]:
        return self.execute(state)
