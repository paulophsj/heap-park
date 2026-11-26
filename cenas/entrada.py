"""Cena 1: organizar a fila da entrada do parque (estrutura: Fila / FIFO)."""
from structures.fila import Queue
from utils.file_util import load_data, visitantes_path
from utils.terminal import (cor, limpar, titulo, caixa, ler, ler_opcao, pausa,
                            VERDE, VERMELHO, AMARELO, CINZA, NEGRITO)

CAPACIDADE = 10
META = 10
FURAO_APOS = 4   # o furão aparece depois de N atendimentos

CONTEXTO = [
    "O gerente de filas se machucou e você assumiu a ENTRADA do parque.",
    "As pessoas formam uma FILA: quem chega primeiro entra primeiro (FIFO).",
    "A fila aguenta no máximo 10 pessoas. Quem chega com ela cheia desiste.",
    "",
    cor("O que fazer: deixar 10 visitantes entrarem, respeitando a ordem.", NEGRITO),
]


class Entrada:
    def __init__(self):
        self.fila = Queue(CAPACIDADE)
        self.nomes = [linha["nome"] for linha in load_data(visitantes_path)]
        self.proximo = 0
        self.atendidos = 0
        self.desistencias = 0
        self.furao_resolvido = False
        self.mensagens = []
        for _ in range(4):
            self.fila.enqueue(self.novo_nome())

    def novo_nome(self) -> str:
        nome = self.nomes[self.proximo % len(self.nomes)]
        self.proximo += 1
        return nome

    def avisar(self, texto: str, codigo: str = ""):
        self.mensagens.append(cor(texto, codigo))

    # ------------------------------------------------------------ ações
    def chegar(self, quantidade: int):
        for _ in range(quantidade):
            nome = self.novo_nome()
            if self.fila.enqueue(nome):
                self.avisar(f"→ {nome} chegou e entrou no FIM da fila.", CINZA)
            else:
                self.desistencias += 1
                self.avisar(f"✗ {nome} chegou, viu a fila cheia (10/10) e foi embora.", VERMELHO)

    def atender_primeiro(self):
        nome = self.fila.dequeue()
        if nome is None:
            self.avisar("A fila está vazia. Espere alguém chegar.", AMARELO)
            return
        self.atendidos += 1
        self.avisar(f"✓ {nome} estava na FRENTE e entrou no parque (desenfileirar).", VERDE)

    def atender_outra(self):
        posicao = ler("  Qual posição você quer atender? ")
        if not posicao.isdigit() or not 1 <= int(posicao) <= self.fila.size():
            self.avisar("Posição inválida.", AMARELO)
            return
        posicao = int(posicao)
        if posicao == 1:
            self.atender_primeiro()
            return
        nome = list(self.fila)[posicao - 1]
        primeiro = self.fila.peek()
        self.avisar(f"✗ Não pode! {nome} está na posição {posicao} e há {posicao - 1} pessoa(s) na frente.",
                    VERMELHO)
        self.avisar(f"  Na fila (FIFO) só sai quem está na FRENTE: agora é a vez de {primeiro}.", VERMELHO)

    def evento_furao(self):
        """Alguém tenta passar na frente de todo mundo."""
        while True:
            limpar()
            titulo("CENA 1 · FILA DA ENTRADA")
            self.mostrar_fila()
            caixa("Problema!", [
                "Um visitante de óculos escuros chegou agora e diz:",
                cor('"Licença! Posso passar na frente de todo mundo?"', AMARELO),
            ])
            print("  1) Mandar ele para o FIM da fila")
            print("  2) Deixar ele passar na frente")
            escolha = ler_opcao("\n  Sua escolha: ", [1, 2])
            if escolha == "1":
                if self.fila.enqueue("Furão"):
                    self.avisar("✓ O Furão foi para o FIM da fila. Quem chega por último entra por último.", VERDE)
                else:
                    self.desistencias += 1
                    self.avisar("✓ A fila estava cheia, então o Furão teve que ir embora.", VERDE)
                self.furao_resolvido = True
                return
            print(cor("\n  Se ele passar na frente, quem chegou antes vai esperar mais e a fila", VERMELHO))
            print(cor("  deixa de ser FIFO. Na fila ninguém fura: ele tem que ir para o fim!", VERMELHO))
            pausa()

    # ------------------------------------------------------------ tela
    def mostrar_fila(self):
        pessoas = list(self.fila)
        vagas = [f"{nome[:6]:^6}" for nome in pessoas] + ["      "] * (CAPACIDADE - len(pessoas))
        numeros = [f"{i + 1:^7}" for i in range(CAPACIDADE)]
        cheia = self.fila.isFull()

        print()
        print(cor("  FRENTE (sai daqui)", VERDE) + " " * 37 + cor("FIM (entra aqui)", CINZA))
        print("  |" + "|".join(vagas) + "|")
        print(cor("  " + "".join(numeros), CINZA))
        barra = "■" * len(pessoas) + "□" * (CAPACIDADE - len(pessoas))
        texto_ocupacao = f"  Ocupação: {barra} {len(pessoas)}/{CAPACIDADE}" + ("  FILA CHEIA!" if cheia else "")
        print(cor(texto_ocupacao, VERMELHO if cheia else ""))
        print(f"  Atendidos: {cor(f'{self.atendidos}/{META}', VERDE)}    Desistências: "
              f"{cor(self.desistencias, VERMELHO if self.desistencias else '')}")
        print()

    def mostrar_tela(self):
        limpar()
        titulo("CENA 1 · FILA DA ENTRADA")
        caixa("O que está acontecendo", CONTEXTO)
        self.mostrar_fila()
        if self.mensagens:
            print(cor("  Última rodada:", NEGRITO))
            for mensagem in self.mensagens:
                print("  " + mensagem)
            print()
        self.mensagens = []


def pergunta():
    opcoes = [
        ("Bruno, Carla, Davi", None),
        ("Davi, Bruno, Carla", "O Davi chegou por último, então não pode ficar na frente. Quem chega entra no FIM."),
        ("Ana, Bruno, Carla, Davi", "A Ana já foi atendida! Atender é tirar quem está na FRENTE."),
        ("Bruno, Davi, Carla", "O Davi não pode entrar no meio da fila. Quem chega vai para o FIM."),
    ]
    while True:
        limpar()
        titulo("PERGUNTA RÁPIDA SOBRE FILA")
        caixa("Pergunta", [
            "A fila tem Ana, Bruno e Carla, nessa ordem (Ana está na frente).",
            "Você atende uma pessoa e, logo depois, chega o Davi.",
            cor("Como a fila fica?", NEGRITO),
        ])
        for i, (texto, _) in enumerate(opcoes, start=1):
            print(f"  {i}) {texto}")
        escolha = int(ler_opcao("\n  Resposta: ", [1, 2, 3, 4]))
        texto, explicacao = opcoes[escolha - 1]
        if explicacao is None:
            print(cor("\n  Correto! Atender = desenfileirar (sai a Ana, que estava na frente).", VERDE))
            print(cor("  Chegar = enfileirar (o Davi entra no fim).", VERDE))
            pausa()
            return
        print(cor(f"\n  Ainda não. {explicacao}", VERMELHO))
        pausa()


def jogar():
    jogo = Entrada()
    while jogo.atendidos < META:
        if not jogo.furao_resolvido and jogo.atendidos >= FURAO_APOS:
            jogo.evento_furao()

        jogo.mostrar_tela()
        print("  1) Atender o primeiro da fila")
        print("  2) Atender outra pessoa da fila")
        print("  3) Esperar (deixar mais gente chegar)")
        print("  0) Voltar ao menu")
        escolha = ler_opcao("\n  O que você faz? ", [1, 2, 3, 0])

        if escolha == "0":
            return
        if escolha == "1":
            jogo.atender_primeiro()
            jogo.chegar(1)
        elif escolha == "2":
            jogo.atender_outra()
            jogo.chegar(1)
        else:
            jogo.avisar("Você esperou um pouco...", CINZA)
            jogo.chegar(3)

    jogo.mostrar_tela()
    caixa("Missão cumprida!", [
        cor(f"Você deixou {META} visitantes entrarem sempre pela FRENTE da fila.", VERDE),
        f"Desistências por fila cheia: {jogo.desistencias}",
        "",
        "Resumo: enfileirar = entrar no FIM; desenfileirar = sair pela FRENTE.",
    ])
    pausa()
    pergunta()
