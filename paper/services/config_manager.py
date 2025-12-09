from pathlib import Path
from typing import Dict

class ConfigManager:
    config_path: Path
    settings: Dict

    @property
    def config_path(self):
        return self.config_path

    @property
    def settings(self):
        return self.settings


    @config_path.setter
    def config_path(self, path: str):
        config_path = Path(path)

        if not config_path:
            raise ValueError("Caminho inválido")
        
        self.config_path = config_path

    @settings.setter
    def settings(self, settings : Dict):

        if not settings:
            raise ValueError("Configurações inválidas")
        
        self.settings = settings

    def load_configs(self):
        # TODO Aqui devemos ler o arquivo pelo path e salvar em um dicionario
        pass

    def get_setting(self, key: str) -> str:
        return self.settings[str]
    
    def update_setting(self, key: str, value: str):
        # TODO: Implementar validação validação
        self.settings[key] = value
