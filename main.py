"""Heap Park: organizador de filas de um parque de diversões (versão terminal).

Estruturas usadas:
  - Fila (FIFO, com nós encadeados) na entrada do parque  -> structures/fila.py
  - Max-heap em vetor + Heapsort no relatório de fechamento -> structures/heap.py
  - Tuplas (pessoas, nome) e dicionários lidos dos CSVs em data/
"""
from cenas import entrada, relatorio
from utils.terminal import cor, limpar, titulo, caixa, ler_opcao, NEGRITO, CINZA


def menu():
    while True:
        limpar()
        titulo("HEAP PARK · ORGANIZADOR DE FILAS")
        caixa("Contexto", [
            "O gerente de filas do parque se machucou e você vai substituí-lo hoje.",
            "São duas tarefas:",
            "",
            cor("1. Fila da entrada", NEGRITO) + ": atender os visitantes na ordem certa (FIFO).",
            cor("2. Relatório", NEGRITO) + ": ordenar os brinquedos mais visitados com HEAPSORT.",
        ])
        print()
        print("  1) Fila da entrada            (estrutura: Fila)")
        print("  2) Relatório de fechamento    (estrutura: Max-heap + Heapsort)")
        print("  0) Sair")
        escolha = ler_opcao("\n  Escolha: ", [1, 2, 0])

        if escolha == "1":
            entrada.jogar()
        elif escolha == "2":
            relatorio.jogar()
        else:
            print(cor("\n  Até a próxima!\n", CINZA))
            return


if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, SystemExit):
        print(cor("\n  Até a próxima!\n", CINZA))
