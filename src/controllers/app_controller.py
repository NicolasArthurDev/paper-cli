import typer

from src.views.cli_view import CLIView

from .config_manager import ConfigManager
from .search_controller import SearchController

cli_view = CLIView()


class AppController:
    @staticmethod
    def search(query: str, type: str):
        """Realiza busca de artigos ou pesquisadores"""
        resultado = SearchController.search(query=query, type=type)
        cli_view.display_results(resultado)

        while True:
            new_command = (
                typer.prompt("""A partir destes resultados, você pode:
- 'search' para nova busca
- 'details' para ver mais detalhes de um item
- 'summary' para gerar um resumo com IA
- 'chat' para conversar sobre os resultados
- 'back' para voltar ao menu principal\n\n> """)
                .strip()
                .lower()
            )

            match new_command:
                case "search":
                    new_type = typer.prompt(
                        "O que você quer pesquisar? (paper/person)", default="paper"
                    )
                    new_query = typer.prompt(
                        "Digite sua nova consulta", default="Attention Is All You Need"
                    )
                    AppController.search(query=new_query, type=new_type)
                    break
                case "details":
                    item_index = typer.prompt(
                        "Digite o número do item para ver detalhes",
                        default="1",
                        type=int,
                    )
                    if 1 <= item_index <= len(resultado):
                        item = resultado[item_index - 1]
                        SearchController.get_details(item=item)
                    else:
                        typer.echo(
                            f"Erro: Número inválido. Escolha entre 1 e {len(resultado)}"
                        )
                case "summary":
                    item_index = typer.prompt(
                        "Digite o número do item para gerar resumo",
                        default="1",
                        type=int,
                    )
                    if 1 <= item_index <= len(resultado):
                        item = resultado[item_index - 1]
                        AppController.summary(item=item)
                    else:
                        typer.echo(
                            f"Erro: Número inválido. Escolha entre 1 e {len(resultado)}"
                        )
                case "chat":
                    AppController.chat(query=None)
                    break
                case "back":
                    break
                case _:
                    typer.echo("Comando não reconhecido. Tente novamente.")

    @staticmethod
    def summary(item):
        """Gera resumo com IA para um artigo ou pesquisador"""
        try:
            controller = SearchController()
            summary_text = cli_view.with_loading(controller.generate_summary, item)
            if summary_text is not None:
                cli_view.display_summary(summary_text)
            else:
                typer.echo("\nErro: Não foi possível gerar o resumo.", err=True)
        except ValueError as e:
            typer.echo(f"\nErro: {str(e)}", err=True)
        except Exception as e:
            typer.echo(f"\nErro ao gerar resumo: {str(e)}", err=True)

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
            command = (
                typer.prompt(
                    "> ",
                )
                .strip()
                .lower()
            )

            match command:
                case "search":
                    type = typer.prompt(
                        "O que você quer pesquisar? (paper/person)", default="paper"
                    )
                    query = typer.prompt("O que você deseja buscar?")
                    try:
                        AppController.search(query=query, type=type)
                    except ValueError as e:
                        typer.echo(f"\nErro: {str(e)}", err=True)
                        continue
                case "chat":
                    question = typer.prompt("Digite sua pergunta")
                    AppController.chat(query=question)
                case "config":
                    AppController.config()
                case "help":
                    typer.echo(
                        "Comandos disponíveis: search, summary, chat, config, "
                        "help, exit"
                    )
                case "exit" | "quit" | "sair":
                    typer.echo("Saindo da aplicação. Até mais!")
                    break
                case "clear":
                    typer.clear()
                case _:
                    typer.echo("Comando não reconhecido. Tente novamente.")
