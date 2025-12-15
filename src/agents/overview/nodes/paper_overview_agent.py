from pathlib import Path
from typing import Any

from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage

from src.agents.base_ai_node import BaseAINode
from src.agents.update import Update
from src.models.paper import Paper
from src.utils.prompt_manager import PromptManager


class PaperOverviewAgent(BaseAINode[dict[str, Any]]):
    """Agente que cria resumos de artigos científicos."""

    def __init__(self, model, prompts_path: Path):
        super().__init__(model)
        self.prompt_manager = PromptManager(prompts_path)

    # TODO: adptar para aceitar os prompts configurados do usuário caso existam
    def build_context(self, state: dict[str, Any]) -> list[BaseMessage]:
        """Constrói o contexto com informações do artigo."""
        paper: Paper | None = state.get("paper")
        if not paper:
            raise ValueError("Estado deve conter um objeto 'paper'")

        system_prompt = self.prompt_manager.get("paper_overview", "system_prompt")

        task = self.prompt_manager.get(
            "paper_overview",
            "task",
            title=paper.title or "N/A",
            authors=", ".join(paper.authors) if paper.authors else "N/A",
            year=paper.year or "N/A",
            venue=paper.venue or "N/A",
            citation_count=paper.citation_count or "N/A",
            doi=paper.doi or "N/A",
            url=paper.url or "N/A",
            content=paper.content or "Não disponível",
        )

        return [SystemMessage(content=system_prompt), HumanMessage(content=task)]

    def parse_output(self, raw: Any, state: dict[str, Any]) -> Update:
        """Processa a resposta da LLM e retorna o overview gerado."""
        overview = raw.content if hasattr(raw, "content") else str(raw)
        return {"overview": overview, "paper": state.get("paper")}
