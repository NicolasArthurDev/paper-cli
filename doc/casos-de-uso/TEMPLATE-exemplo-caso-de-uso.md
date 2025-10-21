# Exemplo de Caso de Uso

Lorem ipsum dolor sit amet consectetur adipiscing elit quisque faucibus ex sapien vitae pellentesque sem placerat in id cursus mi pretium tellus duis convallis tempus leo eu aenean sed diam urna tempor pulvinar vivamus fringilla lacus nec metus bibendum egestas iaculis massa nisl malesuada lacinia integer nunc posuere ut hendrerit semper vel class aptent taciti sociosqu ad litora torquent per conubia nostra inceptos himenaeos orci varius natoque penatibus et magnis dis parturient montes nascetur ridiculus mus donec rhoncus eros lobortis nulla molestie mattis scelerisque maximus eget fermentum odio phasellus non purus est efficitur laoreet mauris pharetra vestibulum fusce dictum risus.

## Caso de Uso: Registrar Pedido de Compra

**Ator primário**: Cliente <br>
**Meta no contexto**: Permitir que o cliente registre um pedido com um ou mais produtos disponíveis no catálogo. <br>
**Pré-condições**: O cliente está autenticado no sistema. <br>
**Pós-condições**: Um novo pedido é criado e armazenado com seus itens e valor total. <br>
**Disparador**: O cliente decide realizar uma compra. <br>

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