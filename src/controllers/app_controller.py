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

        new_command = typer.prompt("""A partir destes resultados, você pode:
- 'search' para nova busca
- 'details' para ver mais detalhes de um item
- 'chat' para conversar sobre os resultados \n\n> """).strip().lower()
        
        match new_command:
            case "search":
                new_type = typer.prompt("O que você quer pesquisar? (paper/person)", default="paper")
                new_query = typer.prompt("Digite sua nova consulta", default="Machine Learning")
                AppController.search(query=new_query, type=new_type)
            case "details":
                item_index = typer.prompt("Digite o número do item para ver detalhes", default="1", type=int)
                item = resultado[item_index - 1]
                SearchController.get_details(item=item)
            case "chat":
                AppController.chat(query=None)
            case _:
                typer.echo("Comando não reconhecido. Retornando ao menu principal.")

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
                    type = typer.prompt("O que você quer pesquisar? (paper/person)", default="paper")
                    query = typer.prompt("O que você deseja buscar?")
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
        