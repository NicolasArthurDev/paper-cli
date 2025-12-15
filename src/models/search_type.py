from enum import Enum


class SearchType(str, Enum):
    """Tipos de resultados de busca suportados."""

    PAPER = "paper"
    RESEARCHER = "researcher"
