from unittest.mock import Mock, patch

import pytest

from src.agents.overview.workflow import OverviewWorkflow
from src.controllers.search_controller import SearchController
from src.models import Paper, Researcher
from src.services.llm import LLMService


class TestSearchController:
    """Testes para SearchController."""

    @pytest.fixture
    def mock_config_manager(self):
        """Cria mock do ConfigManager."""
        with patch("src.controllers.search_controller.ConfigManager") as mock:
            instance = Mock()
            instance.exists_config.return_value = True
            instance.load_configs.return_value = None
            instance.get_provider.return_value = "openai"
            instance.get_api_key.return_value = "test_key"
            mock.return_value = instance
            yield mock

    @pytest.fixture
    def mock_llm_service(self):
        """Cria mock do LLMService."""
        with patch("src.controllers.search_controller.LLMService") as mock:
            instance = Mock(spec=LLMService)
            mock.from_provider.return_value = instance
            yield mock

    @pytest.fixture
    def mock_overview_workflow(self):
        """Cria mock do OverviewWorkflow."""
        with patch("src.controllers.search_controller.OverviewWorkflow") as mock:
            instance = Mock(spec=OverviewWorkflow)
            instance.run.return_value = {"overview": "Test overview"}
            mock.return_value = instance
            yield mock

    @pytest.fixture
    def mock_search_service(self):
        """Cria mock do SearchService."""
        with patch("src.controllers.search_controller.SearchService") as mock:
            yield mock

    @pytest.fixture
    def mock_cli_view(self):
        """Cria mock do CLIView."""
        with patch("src.controllers.search_controller.CLIView") as mock:
            yield mock

    def test_init_creates_services(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve inicializar todos os serviços."""
        controller = SearchController()

        assert controller.search_service is not None
        assert controller.view is not None
        assert controller.config_manager is not None
        assert controller.llm_service is not None
        assert controller.overview_workflow is not None

    def test_init_raises_if_config_not_found(self):
        """Deve lançar ValueError se configuração não encontrada."""
        with patch("src.controllers.search_controller.ConfigManager") as mock_config:
            instance = Mock()
            instance.exists_config.return_value = False
            mock_config.return_value = instance

            with pytest.raises(ValueError, match="Configuração não encontrada"):
                SearchController()

    def test_init_raises_if_provider_not_configured(self):
        """Deve lançar ValueError se provider não configurado."""
        with patch("src.controllers.search_controller.ConfigManager") as mock_config:
            instance = Mock()
            instance.exists_config.return_value = True
            instance.load_configs.return_value = None
            instance.get_provider.side_effect = ValueError("Provider não configurado")
            mock_config.return_value = instance

            with pytest.raises(ValueError, match="Provider não configurado"):
                SearchController()

    def test_search_papers_calls_search_service(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve chamar search_service.search_papers."""
        mock_papers = [
            Paper(title="Paper 1", authors=["Author 1"]),
            Paper(title="Paper 2", authors=["Author 2"]),
        ]

        mock_service_instance = Mock()
        mock_service_instance.search_papers.return_value = mock_papers
        mock_search_service.return_value = mock_service_instance

        mock_view_instance = Mock()
        mock_view_instance.with_loading.return_value = mock_papers
        mock_cli_view.return_value = mock_view_instance

        controller = SearchController()
        results = controller._search_papers("test query")

        assert len(results) == 2
        assert results[0].title == "Paper 1"
        mock_view_instance.with_loading.assert_called_once()

    def test_search_papers_returns_empty_if_no_results(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve retornar lista vazia se não houver resultados."""
        mock_service_instance = Mock()
        mock_service_instance.search_papers.return_value = []
        mock_search_service.return_value = mock_service_instance

        mock_view_instance = Mock()
        mock_view_instance.with_loading.return_value = []
        mock_cli_view.return_value = mock_view_instance

        controller = SearchController()
        results = controller._search_papers("test query")

        assert results == []

    def test_search_papers_handles_exception(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve tratar exceção e retornar lista vazia."""
        mock_service_instance = Mock()
        mock_service_instance.search_papers.side_effect = Exception("Network error")
        mock_search_service.return_value = mock_service_instance

        mock_view_instance = Mock()
        mock_view_instance.with_loading.side_effect = Exception("Network error")
        mock_cli_view.return_value = mock_view_instance

        controller = SearchController()

        with patch("typer.echo"):
            results = controller._search_papers("test query")

        assert results == []

    def test_search_researchers_calls_search_service(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve chamar search_service.search_researchers."""
        mock_researchers = [
            Researcher(name="Researcher 1"),
            Researcher(name="Researcher 2"),
        ]

        mock_service_instance = Mock()
        mock_service_instance.search_researchers.return_value = mock_researchers
        mock_search_service.return_value = mock_service_instance

        mock_view_instance = Mock()
        mock_view_instance.with_loading.return_value = mock_researchers
        mock_cli_view.return_value = mock_view_instance

        controller = SearchController()
        results = controller._search_researchers("test query")

        assert len(results) == 2
        assert results[0].name == "Researcher 1"

    def test_search_static_method_routes_to_papers(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve rotear para _search_papers quando type='paper'."""
        mock_papers = [Paper(title="Test", authors=["Author"])]

        mock_service_instance = Mock()
        mock_service_instance.search_papers.return_value = mock_papers
        mock_search_service.return_value = mock_service_instance

        mock_view_instance = Mock()
        mock_view_instance.with_loading.return_value = mock_papers
        mock_cli_view.return_value = mock_view_instance

        results = SearchController.search("test", "paper")

        assert len(results) == 1
        assert isinstance(results[0], Paper)

    def test_search_static_method_routes_to_researchers(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve rotear para _search_researchers quando type='person'."""
        mock_researchers = [Researcher(name="Test")]

        mock_service_instance = Mock()
        mock_service_instance.search_researchers.return_value = mock_researchers
        mock_search_service.return_value = mock_service_instance

        mock_view_instance = Mock()
        mock_view_instance.with_loading.return_value = mock_researchers
        mock_cli_view.return_value = mock_view_instance

        results = SearchController.search("test", "person")

        assert len(results) == 1
        assert isinstance(results[0], Researcher)

    def test_search_static_method_returns_empty_for_invalid_type(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
    ):
        """Deve retornar lista vazia para tipo inválido."""
        with patch("typer.echo"):
            results = SearchController.search("test", "invalid")

        assert results == []

    def test_get_details_calls_view(self):
        """Deve chamar view.display_details."""
        mock_paper = Paper(title="Test", authors=["Author"])

        with patch("src.controllers.search_controller.CLIView") as mock_view:
            mock_view_instance = Mock()
            mock_view.return_value = mock_view_instance

            SearchController.get_details(mock_paper)

            mock_view_instance.display_details.assert_called_once_with(mock_paper)

    def test_generate_summary_creates_state_and_runs_workflow(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve criar OverviewState e executar workflow."""
        mock_paper = Paper(title="Test", authors=["Author"], abstract="Test abstract")

        controller = SearchController()
        summary = controller.generate_summary(mock_paper)

        assert summary == "Test overview"
        mock_overview_workflow.return_value.run.assert_called_once()

    def test_generate_summary_raises_if_none_input(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve lançar ValueError se input for None."""
        controller = SearchController()

        with pytest.raises(ValueError, match="Search result não pode ser None"):
            controller.generate_summary(None)

    def test_generate_summary_raises_if_empty_context(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve lançar ValueError se não houver dados suficientes."""
        mock_paper = Paper(title="", authors=[])

        controller = SearchController()

        with pytest.raises(ValueError, match="Dados insuficientes"):
            controller.generate_summary(mock_paper)

    def test_initialize_llm_service_sets_openai_env_var(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve definir variável de ambiente OPENAI_API_KEY."""
        mock_config_instance = mock_config_manager.return_value
        mock_config_instance.get_provider.return_value = "openai"
        mock_config_instance.get_api_key.return_value = "test_openai_key"

        with patch.dict("os.environ", {}, clear=True):
            SearchController()

            import os

            assert os.environ.get("OPENAI_API_KEY") == "test_openai_key"

    def test_initialize_llm_service_sets_gemini_env_var(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve definir variável de ambiente GOOGLE_API_KEY."""
        mock_config_instance = mock_config_manager.return_value
        mock_config_instance.get_provider.return_value = "gemini"
        mock_config_instance.get_api_key.return_value = "test_gemini_key"

        with patch.dict("os.environ", {}, clear=True):
            SearchController()

            import os

            assert os.environ.get("GOOGLE_API_KEY") == "test_gemini_key"

    def test_initialize_llm_service_calls_from_provider(
        self,
        mock_config_manager,
        mock_llm_service,
        mock_overview_workflow,
        mock_search_service,
        mock_cli_view,
    ):
        """Deve chamar LLMService.from_provider com parâmetros corretos."""
        SearchController()

        mock_llm_service.from_provider.assert_called_once_with(
            provider_name="openai",
            model=None,
            temperature=0.7,
        )

    def test_initialize_llm_service_raises_on_config_error(self):
        """Deve lançar ValueError se houver erro ao carregar configuração."""
        with patch("src.controllers.search_controller.ConfigManager") as mock_config:
            instance = Mock()
            instance.exists_config.return_value = True
            instance.load_configs.side_effect = Exception("Config error")
            mock_config.return_value = instance

            with pytest.raises(ValueError, match="Erro ao carregar configuração"):
                SearchController()
