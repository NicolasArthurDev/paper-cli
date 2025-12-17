import os
from pathlib import Path

import typer

from src.agents.overview.states.state import OverviewState
from src.agents.overview.workflow import OverviewWorkflow
from src.controllers.config_manager import ConfigManager
from src.models.paper import Paper
from src.models.researcher import Researcher
from src.models.search_result import SearchResult
from src.services.llm import LLMService
from src.services.search_service import SearchService
from src.views.cli_view import CLIView


class SearchController:
    """Controller responsável por coordenar buscas de artigos e pesquisadores"""

    def __init__(self):
        self.search_service = SearchService()
        self.view = CLIView()
        self.config_manager = ConfigManager()
        try:
            self.llm_service = self._initialize_llm_service()
            self.overview_workflow = OverviewWorkflow(
                self.llm_service, Path("src/agents/prompts.yml")
            )
        except ValueError as e:
            raise ValueError(str(e))

    @staticmethod
    def search(query: str, type: str):
        """
        Realiza busca de artigos ou pesquisadores

        Args:
            query: Termo de busca em linguagem natural
            type: Tipo de busca ('paper' para artigos, 'person' para pesquisadores)
        """
        try:
            controller = SearchController()
        except ValueError:
            raise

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

            # typer.echo(f"========== Encontrados {len(papers)} artigo(s) ==========\n")
            # for i, paper in enumerate(papers, 1):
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

    @staticmethod
    def get_details(item: Paper | Researcher):
        """Obtém detalhes adicionais sobre um artigo ou pesquisador"""
        view = CLIView()
        view.display_details(item)

    def generate_summary(self, search_result: SearchResult) -> str:
        """
        Gera um resumo com IA para um artigo ou pesquisador.

        Args:
            search_result: Instância de Paper ou Researcher

        Returns:
            str: Texto do resumo gerado
        """
        if search_result is None:
            raise ValueError("Search result não pode ser None")

        if not search_result.get_context_data():
            raise ValueError("Dados insuficientes para gerar resumo.")

        state = OverviewState(search_result=search_result)
        result = self.overview_workflow.run(state)
        overview = result.get("overview", "")
        return overview

    def _initialize_llm_service(self) -> LLMService:
        """
        Inicializa o serviço LLM com configuração do ConfigManager.

        Returns:
            LLMService: Instância do serviço LLM inicializada
        """
        # Check if configuration exists
        if not self.config_manager.exists_config():
            raise ValueError(
                "Configuração não encontrada. Execute 'paper config' para "
                "configurar o provider e API key."
            )

        # TODO: separar em um método e encontrar solução para não setar
        # variável de ambiente
        try:
            self.config_manager.load_configs()
            provider = self.config_manager.get_provider()
            api_key = self.config_manager.get_api_key()
        except ValueError as e:
            raise ValueError(str(e))
        except Exception as e:
            raise ValueError(
                f"Erro ao carregar configuração: {str(e)}. Execute 'paper config' "
                "para reconfigurar."
            )

        if provider.lower() == "openai":
            os.environ["OPENAI_API_KEY"] = api_key
        elif provider.lower() == "gemini":
            os.environ["GOOGLE_API_KEY"] = api_key

        return LLMService.from_provider(
            provider_name=provider,
            model=None,
            temperature=0.7,
        )
