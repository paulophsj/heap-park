# Max-heap guardada em vetor e Heapsort.
# Cada elemento do vetor é uma tupla (pessoas, nome_do_brinquedo); tuplas são
# comparadas pelo primeiro campo, então o "maior" é o brinquedo com mais pessoas.


# To heapify a subtree rooted with node i
def heapify(arr, n, i):

    # Initialize largest as root
    largest = i

    # left index = 2*i + 1
    l = 2 * i + 1

    # right index = 2*i + 2
    r = 2 * i + 2

    # If left child is larger than root
    if l < n and arr[l] > arr[largest]:
        largest = l

    # If right child is larger than largest so far
    if r < n and arr[r] > arr[largest]:
        largest = r

    # If largest is not root
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]

        # Recursively heapify the affected sub-tree
        heapify(arr, n, largest)


# Main function to do heap sort
def heapSort(arr):
    n = len(arr)

    # Build heap (rearrange vector)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # One by one extract an element from heap
    for i in range(n - 1, 0, -1):

        # Move current root to end
        arr[0], arr[i] = arr[i], arr[0]

        # Call max heapify on the reduced heap
        heapify(arr, i, 0)


# ---------------------------------------------------------------------------
# Funções de apoio usadas pela tela interativa (o jogador faz as trocas à mão)
# ---------------------------------------------------------------------------

def pai(i):
    return (i - 1) // 2


def sao_pai_e_filho(i, j):
    return (j > 0 and pai(j) == i) or (i > 0 and pai(i) == j)


def trocar(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]


def maior_filho(arr, n, i):
    """Mesmo critério do heapify: devolve o índice do maior filho de i (ou None)."""
    l = 2 * i + 1
    r = 2 * i + 2
    if l >= n:
        return None
    if r < n and arr[r] > arr[l]:
        return r
    return l


def violacoes(arr, n):
    """Pares (pai, filho) em que o pai é MENOR que o filho."""
    return [(pai(f), f) for f in range(1, n) if arr[pai(f)] < arr[f]]


def eh_max_heap(arr, n):
    return not violacoes(arr, n)


def proxima_troca(arr, n, construindo):
    """Próxima troca que o heapSort faria (usada pela dica e pelo passo automático).

    Na construção o heapSort conserta de baixo para cima (i de n//2-1 até 0);
    depois de retirar o topo, o heapify(arr, n, 0) desce de cima para baixo.
    """
    errados = [i for i in range(n // 2)
               if maior_filho(arr, n, i) is not None and arr[maior_filho(arr, n, i)] > arr[i]]
    if not errados:
        return None
    i = max(errados) if construindo else min(errados)
    return i, maior_filho(arr, n, i)


if __name__ == "__main__":
    arr = [9, 4, 3, 8, 10, 2, 5]

    heapSort(arr)

    for i in range(len(arr)):
        print(arr[i], end=" ")
