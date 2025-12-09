# Arquitetura 

A arquitetura adotada é um MVC adaptado. A camada de persistência é simplificada apenas a configuração do usuário. A separação entre controller e view é especialmente útil em um projeto de CLI já que as telas dependem de ASCII art e essa lógica visual poderia poluir o restante do código. 

A respeito das tecnologias utilizadas, o python como linguagem de programação é por familiaridade com a stack e por ser adequado a aplicações que envolvem inteligência artificial, web scraping e CLI. O ecossistema da linguagem oferece bibliotecas consolidadas para esses cenários. 

## Tecnologias

- uv
- Langchain
- Langgraph
- Python
- Typer
- PyTest
- Ruff
- Poe
- SQLite
- Crawl4AI
