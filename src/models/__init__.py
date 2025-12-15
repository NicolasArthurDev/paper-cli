"""Models do domínio da aplicação."""

from src.models.paper import Paper
from src.models.researcher import Researcher
from src.models.search_result import SearchResult
from src.models.search_type import SearchType

__all__ = ["Paper", "Researcher", "SearchResult", "SearchType"]
