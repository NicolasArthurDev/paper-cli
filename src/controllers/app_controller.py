from src.views.cli_view import CLIView
from .search_controller import SearchController
from .config_manager import ConfigManager
import typer

cli_view = CLIView()


class AppController:
    @staticmethod
    def search(query: str, type: str):
        """Realiza busca de artigos ou pesquisadores"""
        resultado = SearchController.search(query=query, type=type)
        cli_view.display_results(resultado)

    @staticmethod
    def chat(query: str | None):
        """Inicia conversa com a base de documentos"""
        pass

    @staticmethod
    def config():
        """Configura preferências do usuário"""
        ConfigManager().init_settings()

    @staticmethod
    def run_interactive():
        """Inicia aplicação interativa"""
        cli_view.display_welcome()

        while True:
            command = typer.prompt("> ",).strip().lower()

            match command:
                case "search":
                    query = typer.prompt("Digite sua consulta", default="Machine Learning")
                    type = typer.prompt("Tipo de busca (paper/person)", default="paper")
                    AppController.search(query=query, type=type)
                case "chat":
                    question = typer.prompt("Digite sua pergunta")
                    AppController.chat(query=question)
                case "config":
                    AppController.config()
                case "help":
                    typer.echo("Comandos disponíveis: search, chat, config, help, exit")
                case "exit" | "quit" | "sair":
                    typer.echo("Saindo da aplicação. Até mais!")
                    break
                case "clear":
                    typer.clear()
                case _:
                    typer.echo("Comando não reconhecido. Tente novamente.")
        