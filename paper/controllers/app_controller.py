from typing import Optional, List
from .search_controller import SearchController

class AppController:
    def search(query: str, type: str):
        """Realiza busca de artigos ou pesquisadores"""
        return SearchController.search(query=query, type=type)
        
        
    def chat(question: Optional[str]):
        """Inicia conversa com a base de documentos"""
        pass

    def config(api_key: Optional[str], prompt: Optional[str]):
        """Configura preferências do usuário"""
        pass

    def menu():
        """Exibe menu com comandos disponíveis"""
        pass