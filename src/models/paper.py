from dataclasses import dataclass


@dataclass
class Paper:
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

    def __str__(self) -> str:
        """Representação em string do artigo"""
        authors_str = ", ".join(self.authors[:3])
        if len(self.authors) > 3:
            authors_str += " et al."

        year_str = f" ({self.year})" if self.year else ""
        venue_str = f" - {self.venue}" if self.venue else ""

        return f"{self.title}\n{authors_str}{year_str}{venue_str}"
