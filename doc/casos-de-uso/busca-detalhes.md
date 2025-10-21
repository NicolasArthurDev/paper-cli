# Busca detalhes

Detalhamento do caso de uso de um usuário que vai buscar detalhes sobre os itens que podem ser pesquisados no sistema.

## Caso de Uso: Registrar Pedido de Compra

**Ator primário**: Usuário <br>
**Meta no contexto**: Sistema fornece detalhamento de item pesquisado pelo usuário.<br>
**Pré-condições**: Usuário deve ter configurado sua chave de API de LLM. O usuário deve ter encontrado o item pela busca no sistema<br>
**Pós-condições**: N/A. <br>
**Disparador**: O cliente seleciona item sugerido na busca. <br>

### Cenário: 
1. O cliente acessa a funcionalidade de “Novo Pedido”.
2. O sistema exibe o catálogo de produtos disponíveis.
3. O cliente seleciona os produtos desejados e informa as quantidades.
4. O sistema calcula o valor parcial de cada item com base na quantidade e no preço
do produto.
5. O cliente confirma o pedido.
6. O sistema calcula o valor total do pedido e armazena o pedido com data, valor e
produtos associados.

### Exceções:
**3a.** O cliente não seleciona nenhum produto: O sistema informa que o pedido não pode ser registrado sem produtos. <br>

### Casos Alternativos
Lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam

---

**Prioridade**: Essencial. <br>
**Quando disponível**: Primeira versão. <br>
**Frequência de uso**: Várias vezes por dia. <br>
**Canal com o ator**: Interface web ou aplicativo móvel. <br>
**Atores secundários**: Não há. <br>
**Canais com atores secundários**: Não há. <br>
**Questões em aberto**: Não há. <br>
