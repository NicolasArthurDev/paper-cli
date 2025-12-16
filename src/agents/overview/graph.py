from pathlib import Path
from typing import Literal

from langgraph.graph import END, START, StateGraph

from src.models import SearchType
from src.services.llm import LLMService

from .nodes.paper_overview_agent import PaperOverviewAgent
from .nodes.researcher_overview_agent import ResearcherOverviewAgent
from .states.state import OverviewState


class OverviewGraph:
    def __init__(self, llm_service: LLMService, prompts_path: Path):
        self.llm_service = llm_service
        self.prompts_path = prompts_path

    def build(self):
        workflow = StateGraph(OverviewState)
        nodes = self._build_nodes()

        workflow.add_node("paper", nodes["paper"])
        workflow.add_node("researcher", nodes["researcher"])

        workflow.add_conditional_edges(START, self._route_by_type)
        workflow.add_edge("paper", END)
        workflow.add_edge("researcher", END)

        return workflow.compile()

    def _build_nodes(self) -> dict:
        return {
            "paper": PaperOverviewAgent(self.llm_service, self.prompts_path),
            "researcher": ResearcherOverviewAgent(self.llm_service, self.prompts_path),
        }

    def _route_by_type(self, state: OverviewState) -> Literal["paper", "researcher"]:
        search_result = state.get("search_result")
        if not search_result:
            raise ValueError("Estado deve conter 'search_result'")

        result_type = search_result.get_type()

        if result_type == SearchType.PAPER:
            return "paper"
        elif result_type == SearchType.RESEARCHER:
            return "researcher"
        else:
            raise ValueError(f"Tipo não suportado: {result_type}")
