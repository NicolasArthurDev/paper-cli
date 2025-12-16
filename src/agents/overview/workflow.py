from pathlib import Path

from src.services.llm import LLMService

from .graph import OverviewGraph
from .states.state import OverviewState


class OverviewWorkflow:
    def __init__(self, llm_service: LLMService, prompts_path: Path | None = None):
        self.llm_service = llm_service
        self.prompts_path = prompts_path or Path("src/agents/prompts.yml")

    def run(self, state: OverviewState) -> dict:
        workflow = self._create_workflow()
        return workflow.invoke(state)

    async def arun(self, state: OverviewState) -> dict:
        workflow = self._create_workflow()
        return await workflow.ainvoke(state)

    def _create_workflow(self):
        graph = OverviewGraph(self.llm_service, self.prompts_path)
        return graph.build()
