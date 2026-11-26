"""Funções de apoio para escrever no terminal: cores, títulos, caixas e leitura de opções."""
import os
import re
import sys

os.system("")  # liga as cores ANSI no terminal do Windows
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
CIANO = "\033[96m"
CINZA = "\033[90m"
NEGRITO = "\033[1m"
FIM = "\033[0m"

LARGURA = 78
_ANSI = re.compile(r"\033\[[0-9;]*m")


def cor(texto, codigo: str) -> str:
    return f"{codigo}{texto}{FIM}" if codigo else str(texto)


def tamanho_visivel(texto: str) -> int:
    """Tamanho do texto sem contar os códigos de cor."""
    return len(_ANSI.sub("", texto))


def limpar():
    print("\033[2J\033[H", end="")


def titulo(texto: str):
    print(cor("═" * LARGURA, CIANO))
    print(cor(texto.center(LARGURA), NEGRITO))
    print(cor("═" * LARGURA, CIANO))


def caixa(titulo_caixa: str, linhas: list):
    """Caixa de contexto: explica o que está acontecendo na cena."""
    print(cor(f"┌─ {titulo_caixa} " + "─" * (LARGURA - len(titulo_caixa) - 5) + "┐", CINZA))
    for linha in linhas:
        espaco = LARGURA - 3 - tamanho_visivel(linha)
        print(cor("│ ", CINZA) + linha + " " * max(0, espaco) + cor("│", CINZA))
    print(cor("└" + "─" * (LARGURA - 2) + "┘", CINZA))


def ler(mensagem: str) -> str:
    try:
        return input(mensagem).strip()
    except EOFError:
        print()
        raise SystemExit


def ler_opcao(mensagem: str, validas) -> str:
    validas = [str(v) for v in validas]
    while True:
        resposta = ler(mensagem).lower()
        if resposta in validas:
            return resposta
        print(cor(f"  Opção inválida. Digite uma destas: {', '.join(validas)}", VERMELHO))


def pausa():
    ler(cor("\n  (aperte Enter para continuar) ", CINZA))
