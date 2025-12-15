from pathlib import Path
from typing import Any

import yaml


class PromptManager:
    """
    Gerencia prompts carregados de arquivo YAML com suporte a injeção de variáveis.
    """
    @property
    def data(self) -> dict[str, Any]:
        """Retorna os dados dos prompts."""
        if self._data is None:
            self._data = self._load()
        return self._data

    def __init__(self, yml_path: Path):
        """Inicializa o gerenciador com o caminho do arquivo YAML."""
        self.path = Path(yml_path)
        self._data: dict[str, dict[str, str]] | None = None

    def get(self, name: str, field: str = "system_prompt", **vars: Any) -> str:
        """Retorna o prompt formatado com as variáveis substituídas."""
        item = self.data.get(name)
        if not isinstance(item, dict):
            raise KeyError(f"Prompt '{name}' não encontrado")

        template = item.get(field)
        if not isinstance(template, str):
            raise KeyError(f"Campo '{field}' não encontrado em '{name}'")

        try:
            return template.format(**vars)
        except KeyError as e:
            raise KeyError(f"Variável {e} ausente em '{name}.{field}'")

    def as_dict(self, field: str = "system_prompt") -> dict[str, str]:
        """Retorna todos os prompts do campo especificado como dicionário."""
        out: dict[str, str] = {}
        for name, item in self.data.items():
            if isinstance(item, dict) and isinstance(item.get(field), str):
                out[name] = item[field]
        return out

    def _load(self) -> dict[str, Any]:
        """Carrega e valida os dados do arquivo YAML."""
        with self.path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
        if not isinstance(data, dict):
            raise ValueError(f"YAML inválido: {self.path}")
        return data

