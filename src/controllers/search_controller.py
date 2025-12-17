import typer

from src.models.paper import Paper
from src.models.researcher import Researcher
from src.services.search_service import SearchService
from src.views.cli_view import CLIView



class SearchController:
    """Controller responsável por coordenar buscas de artigos e pesquisadores"""

    def __init__(self):
        self.search_service = SearchService()
        self.view = CLIView()

    @staticmethod
    def search(query: str, type: str):
        """
        Realiza busca de artigos ou pesquisadores

        Args:
            query: Termo de busca em linguagem natural
            type: Tipo de busca ('paper' para artigos, 'person' para pesquisadores)
        """
        controller = SearchController()

        if type == "paper":
            return controller._search_papers(query)
        elif type == "person":
            return controller._search_researchers(query)
        else:
            typer.echo(
                f"Tipo de busca inválido: {type}. Use 'paper' ou 'person'", err=True
            )
            return []

    def _search_papers(self, query: str) -> list[Paper]:
        """Busca documentos científicos na internet"""
        typer.echo(f"Buscando artigos e papers sobre: {query}\n")

        try:
            papers = self.view.with_loading(self.search_service.search_papers, query, 5)

            if not papers:
                typer.echo("Nenhum resultado encontrado. Tente novamente.")
                return []

            #typer.echo(f"========== Encontrados {len(papers)} artigo(s) ==========\n")
            #for i, paper in enumerate(papers, 1):
            #    typer.echo(f"{i}. {paper}\n")
            #    if paper.abstract:
            #        # limita o abstract a 200 caracteres
            #        if len(paper.abstract) > 200:
            #            abstract_preview = paper.abstract[:200] + "..."
            #        else:
            #            abstract_preview = paper.abstract
            #        typer.echo(f"Resumo: {abstract_preview}\n")
            #    if paper.url:
            #        typer.echo(f"URL: {paper.url}\n")
            #    typer.echo("=" * 50)
            return papers

        except Exception as e:
            typer.echo(f"Erro ao realizar busca: {e}", err=True)
            typer.echo("Verifique sua conexão com a internet e tente novamente.")
            return []

    def _search_researchers(self, query: str) -> list[Researcher]:
        """Busca pesquisadores na internet"""
        typer.echo(f"Buscando pesquisadores: {query}\n")

        try:
            researchers = self.view.with_loading(
                self.search_service.search_researchers, query, 5
            )

            if not researchers:
                typer.echo("Nenhum resultado encontrado. Tente novamente.")
                return []

            msg = (
                f"========== Encontrados {len(researchers)} pesquisador(es) =========="
            )
            typer.echo(f"{msg}\n")
            for i, researcher in enumerate(researchers, 1):
                typer.echo(f"{i}. {researcher}\n")
                if researcher.citation_count is not None:
                    typer.echo(f"Citações: {researcher.citation_count}")
                if researcher.paper_count is not None:
                    typer.echo(f"Publicações: {researcher.paper_count}")
                if researcher.orcid:
                    typer.echo(f"ORCID: {researcher.orcid}")
                if researcher.url:
                    typer.echo(f"URL: {researcher.url}\n")
                typer.echo("=" * 50)
            return researchers

        except Exception as e:
            typer.echo(f"Erro ao realizar busca: {e}", err=True)
            typer.echo("Verifique sua conexão com a internet e tente novamente.")
            return []
        
    def get_details(item: Paper | Researcher):
        """Obtém detalhes adicionais sobre um artigo ou pesquisador"""
        CLIView.display_details(item)
        
