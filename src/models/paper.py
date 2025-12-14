from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class Paper:
    """Modelo que representa um artigo científico"""
    title: str
    authors: List[str]
    abstract: Optional[str] = None
    url: Optional[str] = None
    doi: Optional[str] = None
    year: Optional[int] = None
    venue: Optional[str] = None 
    citation_count: Optional[int] = None
    source: Optional[str] = None
    
    def __str__(self) -> str:
        """Representação em string do artigo"""
        authors_str = ", ".join(self.authors[:3])
        if len(self.authors) > 3:
            authors_str += f" et al."
        
        year_str = f" ({self.year})" if self.year else ""
        venue_str = f" - {self.venue}" if self.venue else ""
        
        return f"{self.title}\n{authors_str}{year_str}{venue_str}"
