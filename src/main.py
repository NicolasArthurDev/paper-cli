import typer
from typing import Optional

app = typer.Typer(
    name="paper",
    help="Paper CLI - Sistema de busca de papers e pesquisadores",
    add_completion=False
)

# Subcomandos
@app.command()
def search(
    query: str = typer.Argument(..., help="Consulta em linguagem natural"),
    type: str = typer.Option("paper", help="Tipo: 'paper' ou 'person'")
):
    """Realiza busca de artigos ou pesquisadores"""
    # Chama o controller
    pass

@app.command()
def chat(
    question: Optional[str] = typer.Argument(None, help="Pergunta sobre documentos")
):
    """Inicia conversa com a base de documentos"""
    pass

@app.command()
def config(
    api_key: Optional[str] = typer.Option(None, help="Chave de API LLM"),
    prompt: Optional[str] = typer.Option(None, help="Prompt personalizado para resumos")
):
    """Configura preferências do usuário"""
    pass

@app.command()
def menu():
    """Exibe menu com comandos disponíveis"""
    pass

if __name__ == "__main__":
    app()