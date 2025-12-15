from dataclasses import dataclass

from src.models.search_result import SearchResult
from src.models.search_type import SearchType


@dataclass
class Researcher(SearchResult):
    """Modelo que representa um pesquisador"""

    name: str
    affiliation: str | None = None
    h_index: int | None = None
    citation_count: int | None = None
    paper_count: int | None = None
    url: str | None = None
    orcid: str | None = None
    research_areas: list[str] | None = None
    source: str | None = None
    details: str | None = None
    
    def __str__(self) -> str:
        """Representação em string do pesquisador"""
        affiliation_str = f" - {self.affiliation}" if self.affiliation else ""
        h_index_str = f" (h-index: {self.h_index})" if self.h_index else ""

        return f"{self.name}{affiliation_str}{h_index_str}"

    def get_type(self) -> SearchType:
        """Retorna o tipo do resultado."""
        return SearchType.RESEARCHER

    def get_title(self) -> str:
        """Retorna o nome do pesquisador."""
        return self.name

    def get_url(self) -> str | None:
        """Retorna a URL do pesquisador."""
        return self.url

    def get_context_data(self) -> str:
        return self.details or ""
    
    def get_source(self) -> str | None:
        """Retorna a fonte do pesquisador."""
        return self.source
