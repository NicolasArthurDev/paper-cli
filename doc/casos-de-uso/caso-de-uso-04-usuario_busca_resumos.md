# Busca resumos

Detalhamento do caso de uso que o usuário busca resumo sobre algum dos itens pesquisado no sistema.

## Caso de Uso: Busca resumos

**Ator primário**: Usuário <br>
**Meta no contexto**: Permitir selecionar um dos itens pesquisados e o sistema retornar um resumo sobre ele. <br>
**Pré-condições**: A chave de API deve está configurada e ser válida. <br>
**Pós-condições**: O resumo é apresentado na interface. <br>
**Disparador**: O usuário seleciona um dos itens pesquisados e escolhe a opção de gerar resumo. <br>

### Cenário: 
1. O usuário navega entre os itens.
2. O usuário escolhe um item específico e seleciona a opção de gerar resumos.
3. O sistema gera um resumo com base no item, seguindo o prompt de preferência do usuário ou o padrão.
4. O sistema apresenta na interface o resumo.

### Exceções:
**3a.** Falha na conexão com a internet: O sistema informa que não é possível recuperar os detalhes no momento e sugere tentar novamente. <br>
**3b.** Item não encontrado ou removido da fonte: O sistema informa que o item não está mais disponível e retorna ao menu de busca. <br>
**3c.** Erro na API da LLM: O sistema exibe os detalhes básicos sem o processamento adicional e informa sobre a falha temporária. <br>
**3d.** Chave de API inválida ou expirada: O sistema solicita que o usuário reconfigure sua chave de API. <br>


---

**Prioridade**: Média. <br>
**Quando disponível**: Assim que possível. <br>
**Frequência de uso**: Algumas vezes por uso. <br>
**Canal com o ator**: Interface CLI. <br>
**Atores secundários**: Não há. <br>
**Canais com atores secundários**: Não há. <br>
**Questões em aberto**: Não há. <br>
