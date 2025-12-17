import asyncio
import sys
import threading
import time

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

        panel = Panel(
            welcome_text,
            title="[b]Paper[/b]",
            border_style="bold white",
            width=77,
            title_align="center",
        )
        console.print(panel)

    @staticmethod
    def display_results(results) -> None:
        typer.secho(
            f"\n===================== Encontrados {len(results)} artigo(s) ======================\n",
            bold=True,
            fg=typer.colors.MAGENTA,
        )
        for i, paper in enumerate(results, 1):
            typer.secho(f"{i}. {paper}\n", bold=True)
            if paper.abstract:
                # limita o abstract a 300 caracteres
                if len(paper.abstract) > 300:
                    abstract_preview = paper.abstract[:300] + "..."
                else:
                    abstract_preview = paper.abstract
                typer.echo(f"Resumo: {abstract_preview}\n")
            if paper.url:
                typer.secho(f"URL: {paper.url}\n", bold=True)
            typer.secho(("=" * 77) + "\n", bold=True, fg=typer.colors.MAGENTA)

    @staticmethod
    def display_details(item: SearchResult):
        typer.secho(
            "\n===================== Detalhes do Documento ======================",
            bold=True,
            fg=typer.colors.MAGENTA,
        )
        typer.secho(f"\nTítulo: {item.get_title()}", bold=True)
        typer.secho(
            f"\nURL: {item.get_url()}", bold=True, fg=typer.colors.BLUE, underline=True
        )
        typer.secho(("=" * 77) + "\n", bold=True, fg=typer.colors.MAGENTA)
        typer.secho("\nDigite outro comando: \n")

    @staticmethod
    def display_summary(summary: str):
        typer.secho(
            "\n===================== Resumo Gerado com IA ======================",
            bold=True,
            fg=typer.colors.CYAN,
        )
        typer.echo(f"\n{summary}\n")
        typer.secho(("=" * 77) + "\n", bold=True, fg=typer.colors.CYAN)
        typer.secho("\nDigite outro comando: \n")

    # @staticmethod
    # display_network_graph(graph : AuthorGraph):

    @staticmethod
    def display_chat(chat: Chat):
        # chat_controller = ChatController(chat)
        pass

    def with_loading(self, func, *args, **kwargs):
        result = [None]
        exception: list[Exception | None] = [None]
        done = threading.Event()

        def worker():
            try:
                if asyncio.iscoroutinefunction(func):
                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)
                    try:
                        result[0] = loop.run_until_complete(func(*args, **kwargs))
                    finally:
                        loop.close()
                else:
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
