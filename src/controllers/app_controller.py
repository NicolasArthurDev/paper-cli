from src.views.cli_view import CLIView
from .search_controller import SearchController
from .config_manager import ConfigManager
import typer

cli_view = CLIView()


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
    def config():
        """Configura preferências do usuário"""
        ConfigManager().init_settings()
        
    @staticmethod
    def menu():
        """Exibe menu com comandos disponíveis"""
        pass

    @staticmethod
    def run_interactive():
        """Inicia aplicação interativa"""
        cli_view.display_welcome()
        