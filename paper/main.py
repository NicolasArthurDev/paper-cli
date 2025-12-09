import typer
from typing import Optional
from paper.controllers.app_controller import AppController
from paper.views.cli_view import CLIView

view = CLIView()

app = typer.Typer(
    name="paper",
    help="Paper CLI - Sistema de busca de papers e pesquisadores",
)

# Subcomandos
@app.command()
def search(
    query: str = typer.Argument(..., help="Consulta em linguagem natural"),
    type: str = typer.Option("paper", help="Tipo: 'paper' ou 'person'")
):
    """Realiza busca de artigos ou pesquisadores"""
    AppController.search(query=query, type=type)
    

@app.command()
def chat(
    question: Optional[str] = typer.Argument(None, help="Pergunta sobre documentos")
):
    """Inicia conversa com a base de documentos"""
    AppController.chat(question=question)


@app.command()
def config(
    api_key: Optional[str] = typer.Option(None, help="Chave de API LLM"),
    prompt: Optional[str] = typer.Option(None, help="Prompt personalizado para resumos")
):
    """Configura preferências do usuário"""
    AppController.config(api_key=api_key, prompt=prompt)


@app.command()
def menu():
    """Exibe menu com comandos disponíveis"""
    AppController.menu()

@app.command()
def run():
    view.display_welcome()

if __name__ == "__main__":
    app()