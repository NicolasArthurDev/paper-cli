from .search_controller import SearchController


class AppController:
    @staticmethod
    def search(query: str, type: str):
        """Realiza busca de artigos ou pesquisadores"""
        return SearchController.search(query=query, type=type)

    @staticmethod
    def chat(query: str | None):
        """Inicia conversa com a base de documentos"""
        pass

    @staticmethod
    def config(key: str | None, prompt: str | None):
        """Configura preferências do usuário"""
        pass

    @staticmethod
    def menu():
        """Exibe menu com comandos disponíveis"""
        pass
