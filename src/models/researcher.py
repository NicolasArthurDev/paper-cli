from dataclasses import dataclass


@dataclass
class Researcher:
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

    def __str__(self) -> str:
        """Representação em string do pesquisador"""
        affiliation_str = f" - {self.affiliation}" if self.affiliation else ""
        h_index_str = f" (h-index: {self.h_index})" if self.h_index else ""

        return f"{self.name}{affiliation_str}{h_index_str}"
