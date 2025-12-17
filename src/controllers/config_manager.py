import os

import typer


class ConfigManager:
    config_path: str
    settings: dict

    CONTEUDO_CONFIG_DEFAULT = """
        api_key=
        provider=
        """

    def __init__(self):
        home = os.path.expanduser("~")
        self.config_path = os.path.join(home, ".paper.config")
        self.settings = {}

    def init_settings(self):
        with open(self.config_path, "w") as f:
            f.write(self.CONTEUDO_CONFIG_DEFAULT)

        if os.path.exists(self.config_path):
            self.load_configs()
        else:
            raise FileNotFoundError("Arquivo de configuração não encontrado.")

        self._init_config_file()

    def load_configs(self):
        self.settings = {}
        with open(self.config_path) as f:
            for line in f:
                if line.strip() and not line.startswith("#"):
                    key, value = line.strip().split("=", 1)
                    self.settings[key] = value

    def get_setting(self, key: str) -> str:
        return self.settings[key]

    def set_api_key(self, api_key: str):
        self.settings["api_key"] = api_key
        self._save_configs()

    def set_prompt_summary(self, prompt: str):
        self.settings["summary_prompt"] = prompt
        self._save_configs()

    def set_provider(self, provider: str):
        self.settings["provider"] = provider
        self._save_configs()

    def _save_configs(self):
        with open(self.config_path, "w") as f:
            for key, value in self.settings.items():
                f.write(f"{key}={value}\n")

    def get_api_key(self) -> str:
        api_key = self.settings.get("api_key", "")
        provider = self.settings.get("provider", "").lower()

        # Ollama não requer API key
        if provider == "ollama":
            return api_key

        if not api_key:
            raise ValueError(
                "API key não configurada. Execute 'paper config' para configurar."
            )
        return api_key

    def get_prompt_summary(self) -> str:
        return self.settings.get("summary_prompt", "")

    def get_provider(self) -> str:
        provider = self.settings.get("provider", "")
        if not provider:
            raise ValueError(
                "Provider não configurado. Execute 'paper config' para configurar."
            )
        return provider

    def get_path(self) -> str:
        return self.config_path

    def exists_config(self) -> bool:
        return os.path.exists(self.config_path)

    def _init_config_file(self):
        typer.echo("Carregando configurações...")
        if self.exists_config():
            current_api_key = self.settings.get("api_key", "")
            current_provider = self.settings.get("provider", "")

            provider_prompt = "Provider LLM - openai/gemini/ollama"
            if current_provider:
                provider_prompt += " (deixe vazio para manter atual)"
            else:
                provider_prompt += " (obrigatório)"

            provider = typer.prompt(
                provider_prompt, default="" if current_provider else None
            )
            if not provider and not current_provider:
                typer.echo("Erro: Provider é obrigatório.", err=True)
                raise typer.Exit(1)

            final_provider = (provider or current_provider).lower()

            if final_provider == "ollama":
                api_key = typer.prompt(
                    "Chave de API LLM (opcional para Ollama, deixe vazio para pular)",
                    default="",
                )
            else:
                api_key_prompt = "Chave de API LLM"
                if current_api_key:
                    api_key_prompt += " (deixe vazio para manter atual)"
                else:
                    api_key_prompt += " (obrigatório)"

                api_key = typer.prompt(
                    api_key_prompt, default="" if current_api_key else None
                )
                if not api_key and not current_api_key:
                    typer.echo(
                        "Erro: API key é obrigatória para este provider.", err=True
                    )
                    raise typer.Exit(1)

            prompt = typer.prompt(
                "Prompt personalizado para resumos (opcional, deixe vazio para pular)",
                default="",
            )

            if api_key:
                self.set_api_key(api_key)
            if provider:
                self.set_provider(provider)
            if prompt:
                self.set_prompt_summary(prompt)
            typer.echo("Configurações atualizadas com sucesso.")
        else:
            typer.echo("Criando arquivo de configuração...")

            provider = typer.prompt("Provider LLM - openai/gemini/ollama (obrigatório)")
            if not provider:
                typer.echo("Erro: Provider é obrigatório.", err=True)
                raise typer.Exit(1)
            if provider.lower() == "ollama":
                api_key = typer.prompt(
                    "Chave de API LLM (opcional para Ollama, deixe vazio para pular)",
                    default="",
                )
            else:
                api_key = typer.prompt("Chave de API LLM (obrigatório)")
                if not api_key:
                    typer.echo(
                        "Erro: API key é obrigatória para este provider.", err=True
                    )
                    raise typer.Exit(1)

            prompt = typer.prompt(
                "Prompt personalizado para resumos (opcional, deixe vazio para pular)",
                default="",
            )

            with open(self.config_path, "w") as f:
                f.write(f"api_key={api_key}\n")
                f.write(f"provider={provider}\n")
                if prompt:
                    f.write(f"summary_prompt={prompt}\n")

            self.load_configs()
        typer.echo(f"Arquivo de configuração criado em {self.get_path()}")
