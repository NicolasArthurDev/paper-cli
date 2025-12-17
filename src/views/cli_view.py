import sys
import threading
import time
from typing import List
import typer
from rich.console import Console
from rich.panel import Panel
from src.models.chat import Chat
from src.models.search_result import SearchResult
console = Console()


class CLIView:
    @staticmethod
    def display_welcome():
        welcome_text = """
        Bem-vindo ao Paper CLI!
        Um assistente de pesquisa acadêmica baseado em LLM.
        Digite 'help' para ver os comandos disponíveis.
        """

        panel = Panel(welcome_text,  title="[b]Paper[/b]", border_style="bold white", width=77, title_align="center")
        console.print(panel)

    @staticmethod
    def display_results(results) -> List[SearchResult]:
        for result in results:
            typer.echo(str(result))

    @staticmethod
    def display_details(item: SearchResult):
        typer.echo(f"Título: {item.get_title()}")
        typer.echo(f"URL: {item.get_url()}")
        typer.echo(f"Fonte: {item.get_source()}")
        typer.echo("Detalhes:")
        typer.echo(item.get_context_data())

    # @staticmethod
    # display_network_graph(graph : AuthorGraph):

    @staticmethod
    def display_chat(chat: Chat):
        #chat_controller = ChatController(chat)
        pass








# ANIMACOES ==================================================
    def with_loading(self, func, *args, **kwargs):
        result = [None]
        exception = [None]
        done = threading.Event()

        def worker():
            try:
                result[0] = func(*args, **kwargs)
            except Exception as e:
                exception[0] = e
            finally:
                done.set()

        frames = [
            "| |",
            "/ /",
            "==",
            r"\ \ ",
        ]
        frame_idx = 0

        thread = threading.Thread(target=worker, daemon=True)
        thread.start()

        try:
            while not done.is_set():
                typer.echo(f"\r{frames[frame_idx]}", nl=False)
                sys.stdout.flush()
                frame_idx = (frame_idx + 1) % len(frames)
                time.sleep(0.1)

            thread.join()
            typer.echo("\r" + " " * 30 + "\r", nl=False)

            if exception[0]:
                raise exception[0]

            return result[0]
        except KeyboardInterrupt:
            typer.echo("\r" + " " * 30 + "\r", nl=False)
            raise
