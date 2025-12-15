import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.prompt_manager import PromptManager


@pytest.fixture
def temp_yaml_file():
    """Cria arquivo YAML temporário com dados de teste."""
    data = {
        "saudacao": {
            "system_prompt": "Hello {nome}!",
            "task_prompt": "buzz"
        },
        "analise": {
            "system_prompt": "{a} com {b}",
        },
        "simples": {
            "system_prompt": "prompt simples"
        }
    }
    with NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        yaml.dump(data, f)
        path = Path(f.name)
    yield path
    path.unlink()


def test_init(temp_yaml_file):
    """Testa inicialização básica."""
    pm = PromptManager(temp_yaml_file)
    assert pm.path == temp_yaml_file
    assert pm._data is None


def test_lazy_loading(temp_yaml_file):
    """Testa que dados são carregados apenas quando acessados."""
    pm = PromptManager(temp_yaml_file)
    assert pm._data is None
    _ = pm.data
    assert pm._data is not None


def test_get_basic(temp_yaml_file):
    """Testa get simples sem variáveis."""
    pm = PromptManager(temp_yaml_file)
    result = pm.get("simples")
    assert result == "prompt simples"


def test_get_with_variables(temp_yaml_file):
    """Testa get com substituição de variáveis."""
    pm = PromptManager(temp_yaml_file)
    result = pm.get("saudacao", nome="World")
    assert result == "Hello World!"


def test_get_multiple_variables(temp_yaml_file):
    """Testa get com múltiplas variáveis."""
    pm = PromptManager(temp_yaml_file)
    result = pm.get("analise", a="a", b="b")
    assert result == "a com b"


def test_get_custom_field(temp_yaml_file):
    """Testa get com campo customizado."""
    pm = PromptManager(temp_yaml_file)
    result = pm.get("saudacao", field="task_prompt")
    assert result == "buzz"


def test_get_prompt_not_found(temp_yaml_file):
    """Testa erro quando prompt não existe."""
    pm = PromptManager(temp_yaml_file)
    with pytest.raises(KeyError, match="não encontrado"):
        pm.get("nonexistent")


def test_get_field_not_found(temp_yaml_file):
    """Testa erro quando campo não existe."""
    pm = PromptManager(temp_yaml_file)
    with pytest.raises(KeyError, match="não encontrado em"):
        pm.get("simples", field="nonexistent")


def test_get_missing_variable(temp_yaml_file):
    """Testa erro quando variável não é fornecida."""
    pm = PromptManager(temp_yaml_file)
    with pytest.raises(KeyError, match="ausente"):
        pm.get("saudacao")


def test_as_dict_default_field(temp_yaml_file):
    """Testa as_dict com campo padrão."""
    pm = PromptManager(temp_yaml_file)
    result = pm.as_dict()
    assert "saudacao" in result
    assert "analise" in result
    assert "simples" in result
    assert result["simples"] == "prompt simples"


def test_as_dict_custom_field(temp_yaml_file):
    """Testa as_dict com campos extras."""
    pm = PromptManager(temp_yaml_file)
    result = pm.as_dict(field="task_prompt")
    assert len(result) == 1
    assert result["saudacao"] == "buzz"


def test_invalid_yaml():
    """Testa erro com YAML não-dict."""
    with NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        f.write("- item1\n- item2")
        path = Path(f.name)

    try:
        pm = PromptManager(path)
        with pytest.raises(ValueError, match="inválido"):
            _ = pm.data
    finally:
        path.unlink()


def test_file_not_found():
    """Testa erro quando arquivo não existe."""
    pm = PromptManager(Path("/nao_existe/file.yaml"))
    with pytest.raises(FileNotFoundError):
        _ = pm.data


def test_empty_yaml():
    """Testa arquivo YAML vazio."""
    with NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        f.write("")
        path = Path(f.name)

    try:
        pm = PromptManager(path)
        result = pm.data
        assert result == {}
    finally:
        path.unlink()


def test_extra_variables_ignored(temp_yaml_file):
    """Testa que variáveis extras são ignoradas."""
    pm = PromptManager(temp_yaml_file)
    result = pm.get("simples", extra="ignorada", another="tambem_ignorada")
    assert result == "prompt simples"
