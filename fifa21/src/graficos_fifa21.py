"""Gráficos de distribuição usados nos notebooks do FIFA 21."""
import re

import numpy as np
import pandas as pd
import plotly.graph_objects as go

AZUL = "#2a78d6"


def chave_natural(valor):
    m = re.match(r"\s*(-?\d+(?:\.\d+)?)", valor)
    if m:
        return (0, float(m.group(1)), valor)
    return (1, 0.0, valor)

def distribuicao(serie):
    # Retorna (rótulos, contagens, tipo de gráfico), sempre na ordem natural dos valores
    if pd.api.types.is_integer_dtype(serie) and serie.nunique() <= 100:
        vc = serie.value_counts(dropna=True).sort_index()
        return [str(v) for v in vc.index], vc.values, "barras (valores discretos)"
    if pd.api.types.is_numeric_dtype(serie):
        contagens, bordas = np.histogram(serie.dropna(), bins=50)
        rotulos = [f"{bordas[i]:.4g} a {bordas[i+1]:.4g}" for i in range(len(contagens))]
        return rotulos, contagens, "histograma"
    vc = serie.value_counts(dropna=True)
    if len(vc) > 100:
        vc = vc.head(30)
        tipo = "contagem (30 valores mais frequentes, texto original)"
    else:
        tipo = "contagem (texto original)"
    rotulos = sorted(vc.index.astype(str), key=chave_natural)
    contagens = [int(vc[r]) if r in vc.index else 0 for r in rotulos]
    return rotulos, np.array(contagens), tipo

UNIDADES = {"Height": "cm", "Weight": "kg"}

def grafico_coluna(serie, nome):
    rotulos, contagens, tipo = distribuicao(serie)
    if nome in UNIDADES:
        nome = f"{nome} ({UNIDADES[nome]})"
    fig = go.Figure(go.Bar(x=rotulos, y=contagens, marker_color=AZUL))
    fig.update_layout(
        title=f"{nome} — {tipo}", template="plotly_white", height=380,
        xaxis_title=nome, yaxis_title="Contagem", bargap=0.05,
        xaxis=dict(type="category"),
    )
    return fig
