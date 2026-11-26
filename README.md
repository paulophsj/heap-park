# Heap Park — Organizador de Filas

Projeto Final da disciplina de **Estrutura de Dados**.

O gerente de filas de um parque de diversões se machucou e o jogador assume o lugar dele por um dia.
O programa roda no terminal e tem duas tarefas:

1. **Fila da entrada** — atender os visitantes respeitando a ordem de chegada (FIFO), com capacidade
   máxima de 10 pessoas. Inclui um visitante que tenta furar a fila e uma pergunta sobre filas no final.
2. **Relatório de fechamento** — montar uma **max-heap** com o número de visitantes de cada brinquedo e
   ordenar com **Heapsort**, trocando os nós da árvore passo a passo. No final é exibido o ranking dos
   brinquedos mais visitados.

## Estruturas de dados utilizadas

| Estrutura | Onde é usada | Arquivo |
| --- | --- | --- |
| **Fila** (lista encadeada, FIFO) | Fila da entrada do parque: `enqueue` no fim, `dequeue` na frente, limite de 10 pessoas | `structures/fila.py` |
| **Heap** (max-heap em vetor) | Relatório: o vetor de brinquedos é tratado como árvore binária (`pai = (i-1)//2`, filhos `2i+1` e `2i+2`) | `structures/heap.py` |
| **Heapsort** | Ordena o relatório; o resultado do jogador é conferido com `heapSort()` | `structures/heap.py` |
| **Tupla** | Cada brinquedo é guardado como `(pessoas, nome)` | `cenas/relatorio.py` |
| **Dicionário** | Cada linha dos arquivos CSV é lida como um dicionário | `utils/file_util.py` |

## Requisitos

- **Python 3.9 ou superior**
- Nenhuma biblioteca externa (usa apenas a biblioteca padrão)
- Um terminal com suporte a cores ANSI (Windows Terminal, PowerShell, terminal do VS Code/PyCharm, Linux ou macOS)

## Como rodar

1. Clone o repositório:

   ```bash
   git clone https://github.com/paulophsj/heap-park.git
   cd heap-park
   ```

2. Execute o programa:

   ```bash
   python main.py
   ```

   > No Linux/macOS, use `python3 main.py` se o comando `python` apontar para o Python 2.

3. No menu, escolha a tarefa digitando o número e apertando **Enter**.

## Como jogar

### 1. Fila da entrada

A cada rodada você escolhe uma ação:

- `1` — atender o primeiro da fila (`dequeue`)
- `2` — tentar atender outra pessoa (o jogo explica por que isso não é permitido numa fila)
- `3` — esperar (chegam mais visitantes; se a fila estiver cheia, eles desistem)
- `0` — voltar ao menu

O objetivo é deixar 10 visitantes entrarem respeitando a ordem.

### 2. Relatório com Heapsort

A árvore é desenhada no terminal. Ligações em **vermelho** indicam um pai menor que o filho;
nós em **verde** já estão na parte ordenada do vetor.

| Comando | Ação |
| --- | --- |
| `1 3` | troca as posições 1 e 3 (só é permitido trocar pai com filho) |
| `r` | retira o topo da heap (o maior vai para o fim do vetor) |
| `d` | mostra uma dica da próxima troca |
| `a` | faz um passo automaticamente |
| `0` | volta ao menu |

Etapas:

1. Transformar o vetor em uma **max-heap** (nenhuma ligação vermelha).
2. **Heapsort**: retirar o topo, consertar a heap fazendo o novo topo descer e repetir até ordenar tudo.

## Testando as estruturas separadamente

Cada estrutura tem um exemplo próprio que pode ser executado sozinho:

```bash
python structures/heap.py   # ordena [9, 4, 3, 8, 10, 2, 5] com heapSort
python structures/fila.py   # demonstra enqueue, dequeue, peek, isEmpty e size
```

## Estrutura do projeto

```
heap-park/
├── main.py               # menu principal
├── cenas/
│   ├── entrada.py        # tarefa 1: fila da entrada
│   └── relatorio.py      # tarefa 2: max-heap e heapsort
├── structures/
│   ├── fila.py           # fila com lista encadeada
│   └── heap.py           # heapify e heapSort
├── utils/
│   ├── file_util.py      # leitura dos arquivos CSV
│   └── terminal.py       # cores, caixas de texto e leitura de opções
└── data/
    ├── visitantes.csv    # nomes dos visitantes
    └── brinquedos.csv    # visitantes por brinquedo
```
