from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Researcher:
    """Modelo que representa um pesquisador"""
    name: str
    affiliation: Optional[str] = None
    h_index: Optional[int] = None
    citation_count: Optional[int] = None
    paper_count: Optional[int] = None
    url: Optional[str] = None
    orcid: Optional[str] = None
    research_areas: Optional[List[str]] = None
    source: Optional[str] = None
    
    def __str__(self) -> str:
        """Representação em string do pesquisador"""
        affiliation_str = f" - {self.affiliation}" if self.affiliation else ""
        h_index_str = f" (h-index: {self.h_index})" if self.h_index else ""
        
        return f"{self.name}{affiliation_str}{h_index_str}"
