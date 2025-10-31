# Buscas

Detalhamento do caso de uso de um usuário que realizará buscas de artigos, pesquisadores, editais e programas de graduação/pós-graduação utilizando linguagem natural na interface CLI.

## Caso de Uso: Usuário faz buscas

**Ator primário**: Usuário <br>
**Meta no contexto**: Permitir que o usuário realize buscas inteligentes de artigos, pesquisadores, editais e programas utilizando comandos simples e linguagem natural. <br>
**Pré-condições**: O usuário deve ter conexão com a internet. E ter configurado sua chave de API de LLM. <br>
**Pós-condições**: O resultado da busca é apresentado na saída do terminal que o usuário digitou o comando. <br>
**Disparador**: O usuário utiliza o comando "**search** + comando + argumento". <br>

### Cenário:

1. Usuário inicia a aplicação digitando "**paper**" no terminal.
2. Sistema apresenta a tela inicial com a interface CLI.
3. Usuário digita o comando de busca usando linguagem natural (Exemplo: `search paper "machine learning"` para artigos, `search person "Emerson Ribeiro de Mello"` para pesquisadores, `search grant "FAPESC"` para editais, `**search program "PPGTIC"**` para programas).
4. Sistema exibe indicador de loading enquanto processa a busca.
5. Sistema recupera as informações de fontes confiáveis e processa os dados de forma inteligente e otimizada.
6. Sistema retorna até 5 resultados mais relevantes formatados.
7. Usuário pode navegar pelos resultados, visualizar detalhes ou iniciar conversa com a base de documentos.

### Exceções:

**3a.** Comando digitado incorretamente: O sistema informa o erro e sugere correção do comando. <br>
**5a.** Falha na conexão com internet: O sistema informa que não é possível realizar a busca e sugere verificar a conexão. <br>
**5c.** Chave de API inválida: O sistema solicita que o usuário reconfigure sua chave de API. <br>
**6a.** Nenhum resultado encontrado: O sistema informa que não há resultados e sugere refinar a busca. <br>

### Casos Alternativos:

**8a.** Usuário deseja conversar com a base de documentos: O usuário pode iniciar um chat para fazer perguntas sobre os resultados.

**8b.** Usuário deseja refinar busca: O usuário pode executar nova busca com termos diferentes.

---

**Prioridade**: Máxima. <br>
**Quando disponível**: Primeira versão. <br>
**Frequência de uso**: Várias vezes por dia. <br>
**Canal com o ator**: Interface CLI. <br>
**Atores secundários**: API de LLM, Sistema de Web Scraping, Fontes de dados acadêmicas. <br>
**Canais com atores secundários**: API para LLM, Web Scraping para fontes acadêmicas. <br>
**Questões em aberto**: Definição das fontes confiáveis específicas para cada tipo de busca. <br>
