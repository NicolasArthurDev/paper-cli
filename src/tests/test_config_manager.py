import os
from unittest.mock import mock_open, patch

import pytest
import typer

from src.controllers.config_manager import ConfigManager


class TestConfigManager:
    """Testes para ConfigManager."""

    @pytest.fixture
    def mock_home_path(self, tmp_path):
        """Cria um diretório temporário para testes."""
        return str(tmp_path)

    @pytest.fixture
    def config_manager(self, mock_home_path):
        """Cria uma instância de ConfigManager com path mockado."""
        with patch("os.path.expanduser", return_value=mock_home_path):
            manager = ConfigManager()
            return manager

    def test_init_sets_config_path(self, mock_home_path):
        """Deve definir o caminho do arquivo de configuração no init."""
        with patch("os.path.expanduser", return_value=mock_home_path):
            manager = ConfigManager()
            expected_path = os.path.join(mock_home_path, ".paper.config")
            assert manager.config_path == expected_path
            assert manager.settings == {}

    def test_init_settings_creates_file(self, config_manager):
        """Deve criar arquivo de configuração com conteúdo padrão."""
        with patch("builtins.open", mock_open()) as mock_file:
            with patch.object(config_manager, "load_configs"):
                with patch("os.path.exists", return_value=True):
                    with patch.object(config_manager, "_init_config_file"):
                        config_manager.init_settings()

                        mock_file.assert_called_with(config_manager.config_path, "w")
                        handle = mock_file()
                        handle.write.assert_called_once()

    def test_init_settings_raises_if_file_not_found(self, config_manager):
        """Deve lançar FileNotFoundError se arquivo não existir após criação."""
        with patch("builtins.open", mock_open()):
            with patch("os.path.exists", return_value=False):
                with pytest.raises(
                    FileNotFoundError, match="Arquivo de configuração não encontrado"
                ):
                    config_manager.init_settings()

    def test_load_configs_parses_file(self, config_manager):
        """Deve carregar configurações do arquivo."""
        file_content = "api_key=test_key\nprovider=openai\nsummary_prompt=test prompt\n"
        with patch("builtins.open", mock_open(read_data=file_content)):
            config_manager.load_configs()

            assert config_manager.settings["api_key"] == "test_key"
            assert config_manager.settings["provider"] == "openai"
            assert config_manager.settings["summary_prompt"] == "test prompt"

    def test_load_configs_ignores_comments(self, config_manager):
        """Deve ignorar linhas de comentário."""
        file_content = (
            "# comentário\napi_key=test_key\n# outro comentário\nprovider=openai\n"
        )
        with patch("builtins.open", mock_open(read_data=file_content)):
            config_manager.load_configs()

            assert len(config_manager.settings) == 2
            assert config_manager.settings["api_key"] == "test_key"
            assert config_manager.settings["provider"] == "openai"

    def test_load_configs_ignores_empty_lines(self, config_manager):
        """Deve ignorar linhas vazias."""
        file_content = "api_key=test_key\n\n\nprovider=openai\n"
        with patch("builtins.open", mock_open(read_data=file_content)):
            config_manager.load_configs()

            assert len(config_manager.settings) == 2

    def test_get_setting_returns_value(self, config_manager):
        """Deve retornar valor de configuração."""
        config_manager.settings = {"api_key": "test_key"}
        assert config_manager.get_setting("api_key") == "test_key"

    def test_set_api_key_updates_and_saves(self, config_manager):
        """Deve atualizar api_key e salvar."""
        with patch.object(config_manager, "_save_configs") as mock_save:
            config_manager.set_api_key("new_key")

            assert config_manager.settings["api_key"] == "new_key"
            mock_save.assert_called_once()

    def test_set_prompt_summary_updates_and_saves(self, config_manager):
        """Deve atualizar summary_prompt e salvar."""
        with patch.object(config_manager, "_save_configs") as mock_save:
            config_manager.set_prompt_summary("new prompt")

            assert config_manager.settings["summary_prompt"] == "new prompt"
            mock_save.assert_called_once()

    def test_set_provider_updates_and_saves(self, config_manager):
        """Deve atualizar provider e salvar."""
        with patch.object(config_manager, "_save_configs") as mock_save:
            config_manager.set_provider("gemini")

            assert config_manager.settings["provider"] == "gemini"
            mock_save.assert_called_once()

    def test_save_configs_writes_to_file(self, config_manager):
        """Deve salvar configurações no arquivo."""
        config_manager.settings = {
            "api_key": "test_key",
            "provider": "openai",
            "summary_prompt": "test prompt",
        }

        with patch("builtins.open", mock_open()) as mock_file:
            config_manager._save_configs()

            mock_file.assert_called_once_with(config_manager.config_path, "w")
            handle = mock_file()
            assert handle.write.call_count == 3

    def test_get_api_key_returns_value(self, config_manager):
        """Deve retornar api_key quando configurada."""
        config_manager.settings = {"api_key": "test_key", "provider": "openai"}
        assert config_manager.get_api_key() == "test_key"

    def test_get_api_key_allows_empty_for_ollama(self, config_manager):
        """Deve permitir api_key vazia para Ollama."""
        config_manager.settings = {"api_key": "", "provider": "ollama"}
        assert config_manager.get_api_key() == ""

    def test_get_api_key_raises_if_empty_for_other_providers(self, config_manager):
        """Deve lançar ValueError se api_key vazia para outros providers."""
        config_manager.settings = {"api_key": "", "provider": "openai"}
        with pytest.raises(ValueError, match="API key não configurada"):
            config_manager.get_api_key()

    def test_get_prompt_summary_returns_value(self, config_manager):
        """Deve retornar summary_prompt."""
        config_manager.settings = {"summary_prompt": "test prompt"}
        assert config_manager.get_prompt_summary() == "test prompt"

    def test_get_prompt_summary_returns_empty_if_not_set(self, config_manager):
        """Deve retornar string vazia se summary_prompt não configurado."""
        config_manager.settings = {}
        assert config_manager.get_prompt_summary() == ""

    def test_get_provider_returns_value(self, config_manager):
        """Deve retornar provider quando configurado."""
        config_manager.settings = {"provider": "openai"}
        assert config_manager.get_provider() == "openai"

    def test_get_provider_raises_if_not_set(self, config_manager):
        """Deve lançar ValueError se provider não configurado."""
        config_manager.settings = {}
        with pytest.raises(ValueError, match="Provider não configurado"):
            config_manager.get_provider()

    def test_get_path_returns_config_path(self, config_manager):
        """Deve retornar o caminho do arquivo de configuração."""
        assert config_manager.get_path() == config_manager.config_path

    def test_exists_config_returns_true_if_exists(self, config_manager):
        """Deve retornar True se arquivo existe."""
        with patch("os.path.exists", return_value=True):
            assert config_manager.exists_config() is True

    def test_exists_config_returns_false_if_not_exists(self, config_manager):
        """Deve retornar False se arquivo não existe."""
        with patch("os.path.exists", return_value=False):
            assert config_manager.exists_config() is False

    def test_init_config_file_creates_new_config(self, config_manager):
        """Deve criar nova configuração quando arquivo não existe."""
        with patch("os.path.exists", return_value=False):
            with patch("builtins.open", mock_open()) as mock_file:
                with patch("typer.echo"):
                    with patch(
                        "typer.prompt",
                        side_effect=["openai", "test_key", "test prompt"],
                    ):
                        with patch.object(config_manager, "load_configs"):
                            config_manager._init_config_file()

                            mock_file.assert_called_with(
                                config_manager.config_path, "w"
                            )

    def test_init_config_file_updates_existing_config(self, config_manager):
        """Deve atualizar configuração existente."""
        config_manager.settings = {"api_key": "old_key", "provider": "openai"}

        with patch("os.path.exists", return_value=True):
            with patch("typer.echo"):
                with patch("typer.prompt", side_effect=["gemini", "new_key", ""]):
                    with patch.object(config_manager, "set_api_key") as mock_set_api:
                        with patch.object(
                            config_manager, "set_provider"
                        ) as mock_set_provider:
                            config_manager._init_config_file()

                            mock_set_api.assert_called_once_with("new_key")
                            mock_set_provider.assert_called_once_with("gemini")

    def test_init_config_file_allows_empty_api_key_for_ollama(self, config_manager):
        """Deve permitir api_key vazia para Ollama."""
        with patch("os.path.exists", return_value=False):
            with patch("builtins.open", mock_open()):
                with patch("typer.echo"):
                    with patch("typer.prompt", side_effect=["ollama", "", ""]):
                        with patch.object(config_manager, "load_configs"):
                            config_manager._init_config_file()

    def test_init_config_file_requires_api_key_for_other_providers(
        self, config_manager
    ):
        """Deve exigir api_key para outros providers."""
        with patch("os.path.exists", return_value=False):
            with patch("typer.echo"):
                with patch("typer.prompt", side_effect=["openai", None]):
                    with pytest.raises(typer.Exit):
                        config_manager._init_config_file()

    def test_init_config_file_requires_provider(self, config_manager):
        """Deve exigir provider."""
        with patch("os.path.exists", return_value=False):
            with patch("typer.echo"):
                with patch("typer.prompt", side_effect=[None]):
                    with pytest.raises(typer.Exit):
                        config_manager._init_config_file()
