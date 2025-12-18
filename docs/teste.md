# Testes do Paper CLI

Este documento apresenta um resumo dos testes implementados no projeto, como foram conduzidos e os principais problemas encontrados durante o desenvolvimento.

## Sumário dos Testes Existentes

### O que está coberto

Atualmente, o projeto possui **83 testes automatizados** distribuídos em 6 arquivos de teste:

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

Embora os testes cobrem partes importantes do sistema, ainda existem áreas que precisam de cobertura:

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

## Como os Testes Foram Conduzidos

Todos os testes são **automatizados** usando o framework **pytest**. A execução é simples:

```bash
pytest
```

ou usando o gerenciador de tarefas do projeto:

```bash
poe test
```

## Principais Problemas Encontrados e Soluções

### Problema: Mocking de classes complexas do LangChain

**Problema**: As classes do LangChain (como `ChatOpenAI`, `ChatGoogleGenerativeAI`) são complexas e difíceis de mockar corretamente, causando erros sutis nos testes.

**Solução**: Em vez de mockar as classes internas, mockamos a importação no ponto de uso (`@patch("src.services.llm.models.openai_model.ChatOpenAI")`). Isso permite que os testes verifiquem se as classes corretas são instanciadas com os parâmetros corretos, sem precisar mockar toda a hierarquia do LangChain.

### Problema: Testes assíncronos

**Problema**: O LLMService possui métodos assíncronos que precisavam ser testados, mas a configuração inicial do pytest não suportava testes assíncronos.

**Solução**: Adicionamos a marca `@pytest.mark.anyio` nos testes assíncronos e garantimos que o pytest-anyio (ou suporte nativo do pytest) está disponível. Isso permite testar corretamente os métodos `ainvoke` sem necessidade de loops de eventos manuais.

### Problema: Testes dependendo de ordem de execução

**Problema**: Alguns testes falhavam quando executados em conjunto, mas funcionavam isoladamente, indicando dependências implícitas entre testes.

**Solução**: Garantimos que cada teste é independente usando fixtures apropriadas e evitando estado compartilhado. Cada teste que precisa de um `ConfigManager` cria sua própria instância mockada, não dependendo de configurações globais ou estado de outros testes.