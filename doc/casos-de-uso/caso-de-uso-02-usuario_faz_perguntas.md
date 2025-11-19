# Usuário faz perguntas

Detalhamento do caso de uso de um usuário que vai realizar perguntas sobre os itens/documentos que podem ser pesquisados no sistema.

## Caso de Uso: Usuário faz perguntas

**Ator primário**: Usuário <br>
**Meta no contexto**: Usuário tira dúvidas com agente de IA onde o assistente fornece detalhamento completo para a resposta a partir do item pesquisado pelo usuário (artigo, pesquisador, edital ou programa de graduação/pós-graduação).<br>
**Pré-condições**: Usuário deve ter configurado sua chave de API de LLM. O usuário deve ter encontrado o item pela busca no sistema. O sistema deve estar conectado à internet.<br>
**Pós-condições**: O histórico de mensagens é armazenado na máquina do usuário. <br>
**Disparador**: O usuário seleciona um item nos resultados da busca para realizar perguntas. <br>

### Cenário:

1. O usuário navega pelos resultados da busca utilizando a interface CLI.
2. O usuário seleciona um item específico (artigo, pesquisador, edital ou programa).
3. O sistema recupera as informações detalhadas do item de fontes confiáveis.
4. O usuário seleciona a opção de fazer perguntas para o documento resgatado.
5. O sistema disponibiliza a tela de conversa.
6. O usuário manda a primeira mensagem/pergunta.
7. O assistente responde.
8. O sistema armazena o histórico da consulta na máquina do usuário.

### Exceções:

**3a.** Falha na conexão com a internet: O sistema informa que não é possível recuperar os detalhes no momento e sugere tentar novamente. <br>
**3b.** Item não encontrado ou removido da fonte: O sistema informa que o item não está mais disponível e retorna ao menu de busca. <br>
**5a.** Chave de API inválida ou expirada: O sistema solicita que o usuário reconfigure sua chave de API. <br>

### Casos Alternativos:

**6a.** Usuário solicita resumo personalizado:

-   O usuário pode informar preferências específicas para o prompt de resumo.
-   O sistema gera um resumo customizado baseado nas preferências do usuário.
-   Se nenhuma preferência for especificada, o agente responde de forma direta e objetiva.

---

**Prioridade**: Baixa. <br>
**Quando disponível**: Segunda versão. <br>
**Frequência de uso**: Várias vezes por dia. <br>
**Canal com o ator**: Interface CLI. <br>
**Atores secundários**: API de LLM, Fontes de dados acadêmicas (repositórios de artigos, bases de pesquisadores), Sistema de Web Scraping. <br>
**Canais com atores secundários**: API via Internet para LLM e recuperação de dados, Web Scraping para extração de dados das fontes acadêmicas. <br>
**Questões em aberto**: Definição exata das fontes confiáveis a serem utilizadas. Estrutura detalhada da rede de autores/coautores. Estratégias de tratamento de mudanças nas estruturas das páginas alvo do scraping. <br>
