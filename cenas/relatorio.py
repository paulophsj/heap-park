"""Cena 2: relatório de fechamento ordenado com Heapsort (estrutura: Max-heap em vetor)."""
from structures import heap
from utils.file_util import load_data, brinquedos_path
from utils.terminal import (cor, limpar, titulo, caixa, ler, pausa, tamanho_visivel,
                            VERDE, VERMELHO, AMARELO, CIANO, CINZA, NEGRITO)

CONTEXTO = [
    "O parque fechou. O gerente quer saber quais brinquedos receberam",
    "mais visitantes hoje, do mais cheio para o mais vazio.",
    "Os números estão num VETOR que também é uma ÁRVORE binária:",
    "o pai da posição i fica em (i-1)//2 e os filhos em 2i+1 e 2i+2.",
    "",
    cor("Passo 1: virar MAX-HEAP (todo pai maior que os filhos).", NEGRITO),
    cor("Passo 2: HEAPSORT: retirar o topo (o maior) para o fim do vetor,", NEGRITO),
    cor("         consertar a heap e repetir até ordenar tudo.", NEGRITO),
]

AJUDA = [
    f"{cor('1 3', AMARELO)}  troca as posições 1 e 3 (só pai com filho)",
    f"{cor('r', AMARELO)}    retira o topo (quando já for max-heap)",
    f"{cor('d', AMARELO)}    dica        {cor('a', AMARELO)}  faz 1 passo por você        {cor('0', AMARELO)}  voltar",
]

# coluna (no terminal) do centro de cada posição da árvore, nível por nível
COLUNAS = [[39], [21, 57], [12, 30, 48, 66]]


class Relatorio:
    def __init__(self):
        # cada brinquedo é uma tupla (pessoas, nome): a heap compara pelas pessoas
        self.valores = [(int(linha["pessoas"]), linha["nome"]) for linha in load_data(brinquedos_path)]
        self.tamanho = len(self.valores)   # parte do vetor que ainda é heap
        self.fase = 'construir'            # construir, retirar, arrumar, fim
        self.trocas = 0
        self.destaque = ()
        self.mensagens = []

    def avisar(self, texto: str, codigo: str = ""):
        self.mensagens.append(cor(texto, codigo))

    def rotulo(self, i: int) -> str:
        pessoas, nome = self.valores[i]
        return f"{nome} ({pessoas})"

    # ------------------------------------------------------------ regras
    def trocar(self, i: int, j: int):
        if self.fase == 'fim':
            return
        if not (0 <= i < len(self.valores) and 0 <= j < len(self.valores)):
            self.avisar("Posição inexistente. As posições vão de 0 a 6.", AMARELO)
            return
        if i >= self.tamanho or j >= self.tamanho:
            self.avisar("Essa posição já está na parte ordenada (verde). Não mexa nela!", VERMELHO)
            return
        if not heap.sao_pai_e_filho(i, j):
            self.avisar(f"[{i}] e [{j}] não estão ligados. Só dá para trocar um pai com um filho.", VERMELHO)
            return
        if self.fase == 'retirar':
            self.avisar("Já é uma max-heap! Agora digite r para retirar o topo.", AMARELO)
            return
        pai, filho = (i, j) if heap.pai(j) == i else (j, i)
        if self.valores[pai] >= self.valores[filho]:
            self.avisar(f"Não precisa: o pai [{pai}] {self.rotulo(pai)} já é maior que o filho "
                        f"[{filho}] {self.rotulo(filho)}.", AMARELO)
            return
        heap.trocar(self.valores, pai, filho)
        self.trocas += 1
        self.destaque = (pai, filho)
        self.avisar(f"✓ Trocou [{pai}] com [{filho}].", VERDE)
        self.verificar()

    def verificar(self):
        if heap.eh_max_heap(self.valores, self.tamanho):
            if self.fase == 'construir':
                self.avisar(f"É uma MAX-HEAP! O maior, {self.rotulo(0)}, está no topo [0].", VERDE)
            else:
                self.avisar(f"Heap consertada! O novo topo é {self.rotulo(0)}.", VERDE)
            self.avisar("Agora digite r para retirar o topo.", VERDE)
            self.fase = 'retirar'
        else:
            n = len(heap.violacoes(self.valores, self.tamanho))
            self.avisar(f"Ainda há {n} ligação(ões) em vermelho (pai menor que filho).", CINZA)

    def retirar_topo(self):
        if self.fase != 'retirar':
            self.avisar("Ainda não dá: primeiro a árvore precisa ser uma max-heap (sem vermelho).", VERMELHO)
            return
        ultimo = self.tamanho - 1
        maior = self.rotulo(0)
        heap.trocar(self.valores, 0, ultimo)
        self.tamanho -= 1
        self.destaque = (0, ultimo)
        self.avisar(f"✓ O topo {maior} trocou com a posição [{ultimo}] e foi para a parte ordenada.", VERDE)

        if self.tamanho <= 1:
            self.tamanho = 0
            self.fase = 'fim'
        elif heap.eh_max_heap(self.valores, self.tamanho):
            self.fase = 'retirar'
            self.avisar("A heap continua certa. Pode retirar o próximo topo (r).", VERDE)
        else:
            self.fase = 'arrumar'
            self.avisar(f"O novo topo {self.rotulo(0)} ficou pequeno demais.", AMARELO)
            self.avisar("Faça ele DESCER trocando com o MAIOR dos filhos.", AMARELO)

    def dica(self):
        if self.fase in ('construir', 'arrumar'):
            i, j = heap.proxima_troca(self.valores, self.tamanho, construindo=self.fase == 'construir')
            self.destaque = (i, j)
            self.avisar(f"Dica: troque [{i}] {self.rotulo(i)} com o maior filho, [{j}] {self.rotulo(j)}.  "
                        f"Digite: {i} {j}", CIANO)
        elif self.fase == 'retirar':
            self.avisar("Dica: já é uma max-heap. Digite r para retirar o topo.", CIANO)

    def passo_automatico(self):
        if self.fase in ('construir', 'arrumar'):
            i, j = heap.proxima_troca(self.valores, self.tamanho, construindo=self.fase == 'construir')
            self.trocar(i, j)
        elif self.fase == 'retirar':
            self.retirar_topo()

    # ------------------------------------------------------------ desenho
    def cor_no(self, i: int) -> str:
        if i >= self.tamanho:
            return VERDE
        if i in self.destaque:
            return AMARELO
        return NEGRITO

    def desenhar_arvore(self):
        n = len(self.valores)
        for nivel, colunas in enumerate(COLUNAS):
            pedacos = []
            for k, coluna in enumerate(colunas):
                i = 2 ** nivel - 1 + k
                if i < n:
                    texto = f"[{i}] {self.valores[i][0]}"
                    pedacos.append((coluna - len(texto) // 2, texto, self.cor_no(i)))
            print(_montar_linha(pedacos))

            if nivel + 1 < len(COLUNAS):
                for fracao in (1 / 3, 2 / 3):
                    pedacos = []
                    for k, coluna in enumerate(colunas):
                        i = 2 ** nivel - 1 + k
                        for filho, simbolo in ((2 * i + 1, "/"), (2 * i + 2, "\\")):
                            if filho >= n:
                                continue
                            coluna_filho = COLUNAS[nivel + 1][filho - (2 ** (nivel + 1) - 1)]
                            if filho >= self.tamanho:
                                codigo = CINZA
                            elif self.valores[i] < self.valores[filho]:
                                codigo = VERMELHO
                            else:
                                codigo = ""
                            posicao = round(coluna + (coluna_filho - coluna) * fracao)
                            pedacos.append((posicao, simbolo, codigo))
                    print(_montar_linha(pedacos))

    def desenhar_vetor(self):
        celulas = []
        for i, (pessoas, _) in enumerate(self.valores):
            celulas.append(cor(f" {pessoas:>3} ", self.cor_no(i) if i >= self.tamanho or i in self.destaque else ""))
        print("  Vetor:  |" + "|".join(celulas) + "|")
        print(cor("  posição: " + "".join(f"  {i}   " for i in range(len(self.valores))), CINZA))

    def desenhar_tabela(self):
        print(cor("\n  Posição  Brinquedo          Visitantes", CINZA))
        for i, (pessoas, nome) in enumerate(self.valores):
            marca = cor("  ordenado", VERDE) if i >= self.tamanho else ""
            print(cor(f"   [{i}]    {nome:<18} {pessoas:>4}", self.cor_no(i) if i >= self.tamanho else "") + marca)

    def mostrar_tela(self):
        limpar()
        titulo("CENA 2 · RELATÓRIO COM HEAPSORT")
        caixa("O que está acontecendo", CONTEXTO)
        etapa = {
            'construir': "Etapa atual: montar a MAX-HEAP",
            'retirar': "Etapa atual: HEAPSORT · retirar o topo",
            'arrumar': "Etapa atual: HEAPSORT · consertar a heap (fazer o topo descer)",
            'fim': "Heapsort concluído!",
        }[self.fase]
        print(cor(f"\n  {etapa}", CIANO) + cor(f"     (trocas: {self.trocas})", CINZA))
        print(cor("  vermelho = pai menor que filho   verde = já ordenado   amarelo = último movimento\n", CINZA))
        self.desenhar_arvore()
        print()
        self.desenhar_vetor()
        self.desenhar_tabela()
        print()
        for mensagem in self.mensagens:
            print("  " + mensagem)
        self.mensagens = []


def _montar_linha(pedacos) -> str:
    """Junta pedaços (coluna, texto, cor) numa linha, respeitando as colunas."""
    linha = ""
    for coluna, texto, codigo in sorted(pedacos):
        espaco = coluna - tamanho_visivel(linha)
        linha += " " * max(1 if linha else 0, espaco) + cor(texto, codigo)
    return linha


def mostrar_ranking(rel: Relatorio):
    ranking = list(reversed(rel.valores))
    maior = ranking[0][0]

    # confere o resultado do jogador com o heapSort automático
    esperado = [(int(linha["pessoas"]), linha["nome"]) for linha in load_data(brinquedos_path)]
    heap.heapSort(esperado)
    conferencia = (cor("igual ao heapSort() automático ✓", VERDE) if esperado == rel.valores
                   else cor("diferente do heapSort() automático ✗", VERMELHO))

    limpar()
    titulo("RELATÓRIO ENTREGUE AO GERENTE")
    caixa("Resultado", [
        "O heapsort deixou o vetor em ordem CRESCENTE.",
        "Lendo de trás para frente, temos o ranking do mais ao menos visitado.",
        f"Trocas feitas: {rel.trocas}   Resultado: {conferencia}",
    ])
    print()
    for posicao, (pessoas, nome) in enumerate(ranking, start=1):
        barra = "█" * round(30 * pessoas / maior)
        destaque = AMARELO if posicao <= 3 else ""
        print(cor(f"  {posicao}º  {nome:<16} {pessoas:>3}  ", destaque) + cor(barra, CIANO))
    print(cor("\n  Gerente: \"Amanhã coloco mais funcionários nos brinquedos do topo. Obrigado!\"", VERDE))
    pausa()


def jogar():
    rel = Relatorio()
    rel.avisar("Comece montando a max-heap: procure as ligações em vermelho.", CINZA)
    while rel.fase != 'fim':
        rel.mostrar_tela()
        caixa("Comandos", AJUDA)
        comando = ler("  > ").lower().replace(",", " ")

        if comando == "0":
            return
        if comando == "r":
            rel.retirar_topo()
        elif comando == "d":
            rel.dica()
        elif comando == "a":
            rel.passo_automatico()
        else:
            partes = comando.split()
            if len(partes) == 2 and all(p.isdigit() for p in partes):
                rel.trocar(int(partes[0]), int(partes[1]))
            else:
                rel.avisar("Comando não entendido. Exemplo de troca: 1 3", AMARELO)

    rel.mostrar_tela()
    pausa()
    mostrar_ranking(rel)
