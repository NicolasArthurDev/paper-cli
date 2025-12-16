from unittest.mock import patch

import pytest

from src.services.llm import GeminiModel, LLMFactory, OllamaModel, OpenAIModel


class TestLLMFactory:
    """Testes para LLMFactory."""

    @patch("src.services.llm.models.openai_model.ChatOpenAI")
    def test_create_openai_with_default_model(self, mock_chat):
        """Deve criar OpenAIModel com modelo padrão."""
        model = LLMFactory.create_model("openai")
        assert isinstance(model, OpenAIModel)
        mock_chat.assert_called_once()
        assert mock_chat.call_args.kwargs["model"] == "gpt-5.1"

    @patch("src.services.llm.models.openai_model.ChatOpenAI")
    def test_create_openai_with_custom_model(self, mock_chat):
        """Deve criar OpenAIModel com modelo customizado."""
        model = LLMFactory.create_model("openai", model="gpt-5.2")
        assert isinstance(model, OpenAIModel)
        assert mock_chat.call_args.kwargs["model"] == "gpt-5.2"

    @patch("src.services.llm.models.gemini_model.ChatGoogleGenerativeAI")
    def test_create_gemini_with_default_model(self, mock_chat):
        """Deve criar GeminiModel com modelo padrão."""
        model = LLMFactory.create_model("gemini")
        assert isinstance(model, GeminiModel)
        assert mock_chat.call_args.kwargs["model"] == "gemini-2.5-flash-lite"

    @patch("src.services.llm.models.gemini_model.ChatGoogleGenerativeAI")
    def test_create_gemini_with_custom_model(self, mock_chat):
        """Deve criar GeminiModel com modelo customizado."""
        model = LLMFactory.create_model("gemini", model="gemini-3-pro")
        assert isinstance(model, GeminiModel)
        assert mock_chat.call_args.kwargs["model"] == "gemini-3-pro"

    @patch("src.services.llm.models.ollama_model.ChatOllama")
    def test_create_ollama_with_default_model(self, mock_chat):
        """Deve criar OllamaModel com modelo padrão."""
        model = LLMFactory.create_model("ollama")
        assert isinstance(model, OllamaModel)
        assert mock_chat.call_args.kwargs["model"] == "gemma3"

    @patch("src.services.llm.models.ollama_model.ChatOllama")
    def test_create_ollama_with_custom_model(self, mock_chat):
        """Deve criar OllamaModel com modelo customizado."""
        model = LLMFactory.create_model("ollama", model="mistral")
        assert isinstance(model, OllamaModel)
        assert mock_chat.call_args.kwargs["model"] == "mistral"

    @patch("src.services.llm.models.openai_model.ChatOpenAI")
    def test_create_with_temperature(self, mock_chat):
        """Deve criar modelo com temperatura customizada."""
        model = LLMFactory.create_model("openai", temperature=0.5)
        assert isinstance(model, OpenAIModel)
        assert mock_chat.call_args.kwargs["temperature"] == 0.5

    def test_create_with_invalid_provider(self):
        """Deve lançar ValueError para provider inválido."""
        with pytest.raises(ValueError, match="não suportado"):
            LLMFactory.create_model("invalid_provider")

    @patch("src.services.llm.models.openai_model.ChatOpenAI")
    def test_provider_case_insensitive(self, mock_chat):
        """Deve aceitar provider em qualquer case."""
        model = LLMFactory.create_model("OpenAI")
        assert isinstance(model, OpenAIModel)
