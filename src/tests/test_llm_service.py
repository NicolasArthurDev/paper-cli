from unittest.mock import AsyncMock, Mock, patch

import pytest
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage

from src.services.llm import LLMModel, LLMService


class TestLLMService:
    """Testes para LLMService."""

    @pytest.fixture
    def mock_llm_model(self):
        """Cria um mock de LLMModel."""
        mock = Mock(spec=LLMModel)
        mock.invoke.return_value = AIMessage(content="testa resposta")
        mock.ainvoke = AsyncMock(
            return_value=AIMessage(content="testa resposta assíncrona")
        )
        return mock

    @patch("src.services.llm.llm_service.LLMFactory.create_model")
    def test_from_provider_creates_service(self, mock_factory):
        """Deve criar LLMService a partir de provider."""
        mock_factory.return_value = Mock(spec=LLMModel)
        service = LLMService.from_provider("openai")

        assert isinstance(service, LLMService)
        mock_factory.assert_called_once_with("openai", None, 0.7)

    @patch("src.services.llm.llm_service.LLMFactory.create_model")
    def test_from_provider_with_custom_model(self, mock_factory):
        """Deve criar LLMService com modelo customizado."""
        mock_factory.return_value = Mock(spec=LLMModel)
        service = LLMService.from_provider("gemini", model="gemini-3-pro")

        assert isinstance(service, LLMService)
        mock_factory.assert_called_once_with("gemini", "gemini-3-pro", 0.7)

    @patch("src.services.llm.llm_service.LLMFactory.create_model")
    def test_from_provider_with_temperature(self, mock_factory):
        """Deve criar LLMService com temperatura customizada."""
        mock_factory.return_value = Mock(spec=LLMModel)
        service = LLMService.from_provider("openai", temperature=0.3)

        assert isinstance(service, LLMService)
        mock_factory.assert_called_once_with("openai", None, 0.3)

    def test_invoke_with_string(self, mock_llm_model):
        """Deve invocar modelo com string."""
        service = LLMService(mock_llm_model)
        response = service.invoke("testa mensagem")

        assert isinstance(response, AIMessage)
        assert response.content == "testa resposta"
        mock_llm_model.invoke.assert_called_once()

    def test_invoke_with_messages(self, mock_llm_model):
        """Deve invocar modelo com lista de mensagens."""
        service = LLMService(mock_llm_model)
        messages: list[BaseMessage] = [HumanMessage(content="test")]
        response = service.invoke(messages)

        assert isinstance(response, AIMessage)
        mock_llm_model.invoke.assert_called_once_with(messages)

    @pytest.mark.anyio
    async def test_ainvoke_with_string(self, mock_llm_model):
        """Deve invocar modelo assincronamente com string."""
        service = LLMService(mock_llm_model)
        response = await service.ainvoke("test")

        assert isinstance(response, AIMessage)
        assert response.content == "testa resposta assíncrona"
        mock_llm_model.ainvoke.assert_called_once()

    @pytest.mark.anyio
    async def test_ainvoke_with_messages(self, mock_llm_model):
        """Deve invocar modelo assincronamente com lista de mensagens."""
        service = LLMService(mock_llm_model)
        messages: list[BaseMessage] = [HumanMessage(content="test")]
        response = await service.ainvoke(messages)

        assert isinstance(response, AIMessage)
        mock_llm_model.ainvoke.assert_called_once_with(messages)

    def test_get_model(self, mock_llm_model):
        """Deve retornar o modelo."""
        mock_base_model = Mock()
        mock_llm_model.get_model.return_value = mock_base_model

        service = LLMService(mock_llm_model)
        model = service.get_model()

        assert model == mock_base_model
        mock_llm_model.get_model.assert_called_once()
