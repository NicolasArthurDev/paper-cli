from .search_controller import SearchController


class AppController:
    def search(self: str, type: str):
        """Realiza busca de artigos ou pesquisadores"""
        return SearchController.search(query=self, type=type)

    def chat(self: str | None):
        """Inicia conversa com a base de documentos"""
        pass

    def config(self: str | None, prompt: str | None):
        """Configura preferências do usuário"""
        pass

    def menu():
        """Exibe menu com comandos disponíveis"""
        pass
