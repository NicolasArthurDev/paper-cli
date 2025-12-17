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
        """Retorna o conteúdo completo do artigo ou fallback para dados disponíveis."""
        if self.content is not None:
            return self.content
        context_parts = []

        if self.title:
            context_parts.append(f"Title: {self.title}")

        if self.authors:
            authors_str = ", ".join(self.authors)
            context_parts.append(f"Authors: {authors_str}")

        if self.year:
            context_parts.append(f"Year: {self.year}")

        if self.venue:
            context_parts.append(f"Venue: {self.venue}")

        if self.abstract:
            context_parts.append(f"Abstract: {self.abstract}")

        if self.doi:
            context_parts.append(f"DOI: {self.doi}")

        if self.url:
            context_parts.append(f"URL: {self.url}")

        return "\n\n".join(context_parts) if context_parts else ""

    def get_source(self) -> str | None:
        """Retorna a fonte do artigo."""
        return self.source
