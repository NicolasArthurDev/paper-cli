# Busca detalhes

Detalhamento do caso de uso de um usuário que vai buscar detalhes sobre os itens que podem ser pesquisados no sistema.

## Caso de Uso: Buscar Detalhes de Item

**Ator primário**: Usuário <br>
**Meta no contexto**: Sistema fornece detalhamento completo de item pesquisado pelo usuário (artigo, pesquisador, edital ou programa de graduação/pós-graduação).<br>
**Pré-condições**: Usuário deve ter configurado sua chave de API de LLM. O usuário deve ter encontrado o item pela busca no sistema. O sistema deve estar conectado à internet.<br>
**Pós-condições**: O histórico de detalhes visualizados é armazenado na máquina do usuário. <br>
**Disparador**: O usuário seleciona um item nos resultados da busca para ver mais detalhes. <br>

### Cenário: 
1. O usuário navega pelos resultados da busca utilizando a interface CLI.
2. O usuário seleciona um item específico (artigo, pesquisador, edital ou programa).
3. O sistema recupera as informações detalhadas do item de fontes confiáveis.
4. O sistema processa as informações e apresenta os detalhes de forma estruturada.
5. O sistema exibe informações como: título completo, autores, resumo detalhado, ano de publicação, instituições, palavras-chave, etc.
6. O sistema oferece a opção de gerar um resumo personalizado usando LLM.
7. O usuário visualiza as informações detalhadas na interface CLI.
8. O sistema armazena o histórico da consulta na máquina do usuário.

### Exceções:
**3a.** Falha na conexão com a internet: O sistema informa que não é possível recuperar os detalhes no momento e sugere tentar novamente. <br>
**3b.** Item não encontrado ou removido da fonte: O sistema informa que o item não está mais disponível e retorna ao menu de busca. <br>
**4a.** Erro na API da LLM: O sistema exibe os detalhes básicos sem o processamento adicional e informa sobre a falha temporária. <br>
**6a.** Chave de API inválida ou expirada: O sistema solicita que o usuário reconfigure sua chave de API. <br>

### Casos Alternativos:
**6a.** Usuário solicita resumo personalizado: 
- O usuário pode informar preferências específicas para o prompt de resumo.
- O sistema gera um resumo customizado baseado nas preferências do usuário.
- Se nenhuma preferência for especificada, o agente responde de forma direta e objetiva.

**7a.** Usuário deseja explorar rede de autores (para artigos/pesquisadores):
- O sistema apresenta opção de visualizar rede de autores e coautores.
- O usuário pode navegar dinamicamente pela rede de colaborações em formato de lista.

**8a.** Usuário deseja conversar sobre o item:
- O usuário pode iniciar uma conversa com a base de documentos relacionada ao item.

---

**Prioridade**: Essencial. <br>
**Quando disponível**: Segunda versão. <br>
**Frequência de uso**: Várias vezes por dia. <br>
**Canal com o ator**: Interface CLI. <br>
**Atores secundários**: API de LLM, Fontes de dados acadêmicas (repositórios de artigos, bases de pesquisadores), Sistema de Web Scraping. <br>
**Canais com atores secundários**: API via Internet para LLM e recuperação de dados, Web Scraping para extração de dados das fontes acadêmicas. <br>
**Questões em aberto**: Definição exata das fontes confiáveis a serem utilizadas. Estrutura detalhada da rede de autores/coautores. Estratégias de tratamento de mudanças nas estruturas das páginas alvo do scraping. <br>
