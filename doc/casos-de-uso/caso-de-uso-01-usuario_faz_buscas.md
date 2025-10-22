# Exemplo de Caso de Uso

Detalhamento do caso de uso de um usuário que buscará sobre os itens que podem ser pesquisados no sistema.


## Caso de Uso: Usuário faz buscas

**Ator primário**: Usuário <br>
**Meta no contexto**: Permitir que o usuário realize buscas com um ou mais opções de comandos para especificar a pesquisa final. <br>
**Pré-condições**: O usuário deve ter conexão com a internet e ter a versão do python igual ou superior a 3.12. <br>
**Pós-condições**: O resultado da busca é apresentado na saída do terminal que o usuário digitou o comando. <br>
**Disparador**: O usuário utiliza o comando "**/search** + comando + argumento". <br>

### Cenário: 
1. Usuário digita "**paper**" no terminal.
1. Sistema apresenta a tela inicial com uma barra de comandos.
1. Usuário digita o comando "**/search**" + comando + "argumento da busca" (Exemplo: '**/search paper "<u>machine learning</u>"**' para pesquisar artigos sobre machine learning, '**/search person "Emerson Ribeiro de Mello"**' para autores de artigos, '**/search event "Emerson Ribeiro de Mello"**' ou programas, "**/search summary**" para resumos, etc.)
1. Sistema apresentará uma saída de loading até carregar o resultado da busca.
1. Sistema utiliza uma API ou a técnica automatizada web scraping para procurar os melhores documentos de acordo com os argumentos do usuário
1. Sistema apresentará a saída formatada dentro do terminal.
1. Fica a critério do usuário como prosseguir, detalhando, acessando ou conversando com a base de conhecimento via modelo em chat (LLM) 

### Exceções:
**1a.** O usuário digita o comando errado: O sistema informa que o comando foi digitado errado e propõe correção do comando. <br>
**3a.** O usuário digita o comando errado: O sistema informa que o comando foi digitado errado e propõe correção do comando. <br>


### Casos Alternativos
Lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam

---

**Prioridade**: Máxima. <br>
**Quando disponível**: Primeira versão. <br>
**Frequência de uso**: Várias vezes por dia. <br>
**Canal com o ator**: Terminal (CLI - Command Line Interface). <br>
**Atores secundários**: Não há. <br>
**Canais com atores secundários**: Não há. <br>
**Questões em aberto**: Não há. <br>