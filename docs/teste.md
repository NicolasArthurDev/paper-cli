# Testes do Paper CLI

Este documento apresenta um resumo dos testes implementados no projeto.

### Resultado direto do coverage

Relatório gerado via `coverage report` (omitindo `src/tests/*`, `src/agents/*` e `__init__.py`):

```bash
coverage report --omit='src/tests/*,src/agents/*,__init__.py'
```

```text
Name                                      Stmts   Miss  Cover
-------------------------------------------------------------
src/controllers/app_controller.py            83     83     0%
src/controllers/config_manager.py           109      8    93%
src/controllers/search_controller.py        100     12    88%
src/main.py                                  10     10     0%
src/models/chat.py                            5      1    80%
src/models/paper.py                          50     12    76%
src/models/researcher.py                     29      2    93%
src/models/search_result.py                  18      5    72%
src/models/search_type.py                     4      0   100%
src/services/llm/llm_factory.py              19      1    95%
src/services/llm/llm_model.py                19      7    63%
src/services/llm/llm_service.py              22      2    91%
src/services/llm/models/gemini_model.py      19      9    53%
src/services/llm/models/ollama_model.py      19      9    53%
src/services/llm/models/openai_model.py      19      9    53%
src/services/search_service.py              100     86    14%
src/utils/prompt_manager.py                  35      0   100%
src/views/cli_view.py                        74     52    30%
-------------------------------------------------------------
TOTAL                                       734    308    58%
```

## Sumário dos Testes Existentes

### O que está coberto

Atualmente, o projeto possui **83 testes unitários**:

1. **test_config_manager.py** (26 testes)
   - Testes completos do gerenciador de configurações
   - Criação e leitura de arquivos de configuração
   - Validação de API keys para diferentes providers
   - Testes de inicialização e atualização de configurações
   - Validação de regras específicas (ex: API key vazia permitida apenas para Ollama)

2. **test_search_controller.py** (18 testes)
   - Testes do controlador de buscas
   - Inicialização de serviços e validação de configurações
   - Busca de papers e pesquisadores
   - Geração de resumos com IA
   - Roteamento entre diferentes tipos de busca
   - Tratamento de erros e exceções
   - Configuração de variáveis de ambiente para diferentes providers

3. **test_prompt_manager.py** (15 testes)
   - Testes do gerenciador de prompts
   - Carregamento lazy de arquivos YAML
   - Substituição de variáveis em prompts
   - Testes de campos customizados
   - Tratamento de erros (arquivo não encontrado, YAML inválido, variáveis ausentes)

4. **test_llm_factory.py** (9 testes)
   - Testes da factory de modelos LLM
   - Criação de modelos OpenAI, Gemini e Ollama
   - Validação de modelos padrão e customizados
   - Testes de temperatura e parâmetros de configuração
   - Validação de providers inválidos

5. **test_llm_service.py** (8 testes)
   - Testes do serviço LLM
   - Criação de serviços a partir de providers
   - Invocações síncronas e assíncronas
   - Testes com strings e listas de mensagens
   - Integração com modelos LLM

6. **test_search_result.py** (7 testes)
   - Testes dos modelos de dados
   - Verificação de polimorfismo entre Paper e Researcher
   - Testes do enum SearchType
   - Validação de tipos de retorno

### O que ainda não foi testado

- **search_service.py**: O serviço que faz as buscas reais no arXiv não possui testes unitários. Isso inclui:
  - Busca de papers no arXiv
  - Download e extração de texto de PDFs
  - Busca de pesquisadores (quando implementada)
  - Tratamento de erros de rede e timeout

- **app_controller.py**: O controlador principal da aplicação não possui testes:
  - Fluxo interativo de comandos
  - Navegação entre menus
  - Integração entre diferentes funcionalidades

- **cli_view.py**: A camada de visualização CLI não possui testes:
  - Formatação de resultados
  - Exibição de detalhes
  - Indicadores de loading
  - Interface de chat

- **agents/**: Os agentes de IA e workflows não possuem testes:
  - OverviewWorkflow
  - PaperOverviewAgent
  - ResearcherOverviewAgent
  - Estados e transições do grafo

- **main.py**: O ponto de entrada da aplicação não possui testes de integração

- **models/chat.py**: Modelo de chat não possui testes específicos

- **Testes de integração**: Não existem testes que validem o fluxo completo do sistema, desde o comando do usuário até a apresentação dos resultados
