import os
import typer


class ConfigManager:
    config_path: str
    settings: dict

    CONTEUDO_CONFIG_DEFAULT = """
        API_KEY_USER=
        PROMPT_SUMMARY_DEFAULT=Resuma o seguinte texto de forma concisa e clara
        """

    def init_settings(self):
        home = os.path.expanduser("~")
        self.config_path = os.path.join(home, ".paper.config")

        with open(self.config_path, "w") as f:
            f.write(self.CONTEUDO_CONFIG_DEFAULT)

        if os.path.exists(self.config_path):
            self.load_configs()
        else:
            raise FileNotFoundError("Arquivo de configuração não encontrado.")
        
        self._init_config_file()

    def load_configs(self):
        self.settings = {}
        with open(self.config_path, "r") as f:
            for line in f:
                if line.strip() and not line.startswith("#"):
                    key, value = line.strip().split("=", 1)
                    self.settings[key] = value

    def get_setting(self, key: str) -> str:
        return self.settings[key]

    def set_api_key(self, api_key: str):
        self.settings["API_KEY_USER"] = api_key
        self._save_configs()

    def set_prompt_summary(self, prompt: str):
        self.settings["PROMPT_SUMMARY_DEFAULT"] = prompt
        self._save_configs()

    def _save_configs(self):
        with open(self.config_path, "w") as f:
            for key, value in self.settings.items():
                f.write(f"{key}={value}\n")

    def get_api_key(self) -> str:
        return self.settings.get("API_KEY_USER", "")
    
    def get_prompt_summary(self) -> str:
        return self.settings.get("PROMPT_SUMMARY_DEFAULT", "")
    
    def get_path(self) -> str:
        return self.config_path
    
    def exists_config(self) -> bool:
        return os.path.exists(self.config_path)

    def _init_config_file(self):
        typer.echo("Carregando configurações...")
        if self.exists_config():
            api_key = typer.prompt("Chave de API LLM (deixe vazio para manter atual)") or None
            prompt = typer.prompt("Prompt personalizado para resumos (deixe vazio para manter atual)") or None
            if api_key:
                self.set_api_key(api_key)
            if prompt:
                self.set_prompt_summary(prompt)
            typer.echo("Configurações atualizadas com sucesso.")
        else:
            typer.echo("Arquivo de configuração não encontrado. Criando um novo arquivo de configuração com valores padrão.")
            self.init_settings()
        typer.echo(f"Arquivo de configuração criado em {self.get_path()}")