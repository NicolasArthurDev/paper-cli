from typing import TypedDict

from src.models import Paper, Researcher, SearchResult


class OverviewState(TypedDict, total=False):
    """Estado para o workflow de overview."""

    search_result: SearchResult
    paper: Paper | None
    researcher: Researcher | None
    overview: str
    error: str | None
