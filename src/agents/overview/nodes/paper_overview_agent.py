from pathlib import Path
from typing import Any

from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage

from src.agents.base_ai_node import BaseAINode
from src.agents.update import Update
from src.models.paper import Paper
from src.services.llm import LLMService
from src.utils.prompt_manager import PromptManager


class PaperOverviewAgent(BaseAINode[dict[str, Any]]):
    """Agente que cria resumos de artigos científicos."""

    def __init__(self, llm_service: LLMService, prompts_path: Path):
        super().__init__(llm_service)
        self.prompt_manager = PromptManager(prompts_path)

    # TODO: adaptar para aceitar os prompts configurados do usuário caso existam
    def build_context(self, state: dict[str, Any]) -> list[BaseMessage]:
        """Constrói o contexto com informações do artigo."""
        search_result = state.get("search_result")
        if not isinstance(search_result, Paper):
            raise ValueError("Estado deve conter um Paper em 'search_result'")

        system_prompt = self.prompt_manager.get("paper_overview", "system_prompt")

        authors = ", ".join(search_result.authors) if search_result.authors else "N/A"
        task = self.prompt_manager.get(
            "paper_overview",
            "task",
            title=search_result.title or "N/A",
            authors=authors,
            year=search_result.year or "N/A",
            venue=search_result.venue or "N/A",
            citation_count=search_result.citation_count or "N/A",
            doi=search_result.doi or "N/A",
            url=search_result.url or "N/A",
            content=search_result.content or "Não disponível",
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
