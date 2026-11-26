import csv
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

visitantes_path = os.path.join(data_dir, "visitantes.csv")
brinquedos_path = os.path.join(data_dir, "brinquedos.csv")


def load_data(path: str) -> list[dict]:
    """Lê um CSV e devolve uma lista de dicionários (uma linha = um dicionário)."""
    with open(path, newline="", encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))
