"""Converte as medidas do FIFA 21 para cm e kg e separa goleiros de jogadores de linha."""
import re
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parent.parent / "data"


def altura_cm(texto):
    if m := re.fullmatch(r"(\d+)cm", texto):
        return int(m[1])
    if m := re.fullmatch(r"(\d+)'(\d+)\"", texto):
        return round((int(m[1]) * 12 + int(m[2])) * 2.54)
    raise ValueError(f"Altura em formato desconhecido: {texto!r}")


def peso_kg(texto):
    if m := re.fullmatch(r"(\d+)kg", texto):
        return int(m[1])
    if m := re.fullmatch(r"(\d+)lbs", texto):
        return round(int(m[1]) * 0.45359237)
    raise ValueError(f"Peso em formato desconhecido: {texto!r}")


def main():
    df = pd.read_csv(PASTA / "fifa21 raw data v2.csv", low_memory=False)
    df["Height"] = df["Height"].map(altura_cm)
    df["Weight"] = df["Weight"].map(peso_kg)

    goleiro = df["Best Position"] == "GK"
    for nome, parte in [("goleiros.csv", df[goleiro]), ("jogadores_linha.csv", df[~goleiro])]:
        parte.to_csv(PASTA / nome, index=False)
        print(f"{nome}: {len(parte)} linhas, {parte.shape[1]} colunas")


if __name__ == "__main__":
    main()
