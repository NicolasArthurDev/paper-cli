from pathlib import Path
from typing import Any

from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage

from src.agents.base_ai_node import BaseAINode
from src.agents.update import Update
from src.models.researcher import Researcher
from src.services.llm import LLMService
from src.utils.prompt_manager import PromptManager


class ResearcherOverviewAgent(BaseAINode[dict[str, Any]]):
    """Agente que cria resumos de pesquisadores."""

    def __init__(self, llm_service: LLMService, prompts_path: Path):
        super().__init__(llm_service)
        self.prompt_manager = PromptManager(prompts_path)

    def build_context(self, state: dict[str, Any]) -> list[BaseMessage]:
        """Constrói o contexto com informações do pesquisador."""
        search_result = state.get("search_result")
        if not isinstance(search_result, Researcher):
            raise ValueError("Estado deve conter um Researcher em 'search_result'")

        system_prompt = self.prompt_manager.get("researcher_overview", "system_prompt")

        research_areas = (
            ", ".join(search_result.research_areas)
            if search_result.research_areas
            else "N/A"
        )

        task = self.prompt_manager.get(
            "researcher_overview",
            "task",
            researcher_name=search_result.name or "N/A",
            affiliation=search_result.affiliation or "N/A",
            h_index=search_result.h_index or "N/A",
            citation_count=search_result.citation_count or "N/A",
            paper_count=search_result.paper_count or "N/A",
            orcid=search_result.orcid or "N/A",
            url=search_result.url or "N/A",
            research_areas=research_areas,
            details=search_result.details or "Não disponível",
        )

        return [SystemMessage(content=system_prompt), HumanMessage(content=task)]

    def parse_output(self, raw: Any, state: dict[str, Any]) -> Update:
        """Processa a resposta da LLM e retorna o overview gerado."""
        overview = raw.content if hasattr(raw, "content") else str(raw)
        return {"overview": overview}

    def __call__(self, state: dict[str, Any]) -> Update:
        """Executa o agente."""
        messages = self.build_context(state)
        response = self._invoke(messages)
        return self.parse_output(response, state)

    async def execute(self, state: dict[str, Any]) -> Update:
        """Executa o agente de forma assíncrona."""
        messages = self.build_context(state)
        response = await self._ainvoke(messages)
        return self.parse_output(response, state)
