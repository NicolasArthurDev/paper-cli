from typing import TypedDict

from src.models import SearchResult


class OverviewState(TypedDict, total=False):
    """Estado para o workflow de overview."""

    search_result: SearchResult
    overview: str
    error: str | None
