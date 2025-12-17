import typer

from src.controllers.app_controller import AppController
from src.views.cli_view import CLIView

view = CLIView()

app = typer.Typer(
    name="paper",
    help="Paper CLI - Sistema de busca de papers e pesquisadores",
)


@app.command()
def run():
    """Inicia aplicação interativa"""
    AppController.run_interactive()


if __name__ == "__main__":
    app()
