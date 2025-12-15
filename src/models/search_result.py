from abc import ABC, abstractmethod

from src.models.search_type import SearchType


class SearchResult(ABC):
    """Classe base abstrata para resultados de busca.
    """

    @abstractmethod
    def get_type(self) -> SearchType:
        """Retorna o tipo do resultado de busca."""
        raise NotImplementedError

    @abstractmethod
    def get_title(self) -> str:
        """Retorna o título/nome principal do resultado."""
        raise NotImplementedError

    @abstractmethod
    def get_url(self) -> str | None:
        """Retorna a URL do resultado, se disponível."""
        raise NotImplementedError

    @abstractmethod
    def get_context_data(self) -> str:
        """Retorna o conteúdo completo do resultado."""
        raise NotImplementedError

    @abstractmethod
    def get_source(self) -> str | None:
        """Retorna a fonte do resultado."""
        raise NotImplementedError
