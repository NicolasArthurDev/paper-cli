from dataclasses import dataclass

from src.models.search_result import SearchResult
from src.models.search_type import SearchType


@dataclass
class Paper(SearchResult):
    """Modelo que representa um artigo científico"""

    title: str
    authors: list[str]
    abstract: str | None = None
    url: str | None = None
    doi: str | None = None
    year: int | None = None
    venue: str | None = None
    citation_count: int | None = None
    source: str | None = None
    content: str | None = None

    def __str__(self) -> str:
        """Representação em string do artigo"""
        authors_str = ", ".join(self.authors[:3])
        if len(self.authors) > 3:
            authors_str += " et al."

        year_str = f" ({self.year})" if self.year else ""
        venue_str = f" - {self.venue}" if self.venue else ""

        return f"{self.title}\n{authors_str}{year_str}{venue_str}"

    def get_type(self) -> SearchType:
        """Retorna o tipo do resultado."""
        return SearchType.PAPER

    def get_title(self) -> str:
        """Retorna o título do artigo."""
        return self.title

    def get_url(self) -> str | None:
        """Retorna a URL do artigo."""
        return self.url

    def get_context_data(self) -> str:
        return self.content or ""    
    
    def get_source(self) -> str | None:
        """Retorna a fonte do artigo."""
        return self.source
