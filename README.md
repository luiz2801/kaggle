# Kaggle

Análises exploratórias e modelos de classificação, com uma pasta por dataset.

## Estrutura

| Pasta | Dataset | Conteúdo |
|---|---|---|
| [heart/](heart/) | [Heart Failure Prediction](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction) (fedesoriano) | dados, notebooks, scripts, modelos e [dicionário de dados](heart/docs/dicionario_de_dados.md) |
| [fifa21/](fifa21/) | FIFA 21 | dados, notebooks, scripts e [dicionário de dados](fifa21/docs/dicionario_fifa21.md) |
| [student_depression/](student_depression/) | Student Depression Detection Dataset | notebook |
| [nyc_airbnb/](nyc_airbnb/) | New York City Airbnb (2019) | dados |

Dentro de cada pasta, quando houver:

| Subpasta | Conteúdo |
|---|---|
| `data/` | tabelas e outros arquivos de dados |
| `notebooks/` | análises e resultados |
| `src/` | scripts |
| `models/` | modelos treinados (`.joblib`) |
| `docs/` | documentação |

## Como rodar

Testado com Python 3.14.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python heart/src/treino_modelo.py      # árvore de decisão
python heart/src/treino_xgboost.py     # XGBoost
python fifa21/src/preparar_fifa21.py   # separa o FIFA 21 em goleiros e jogadores de linha
```

Rode cada notebook a partir da pasta `notebooks/` em que ele está.

| Notebook | Conteúdo |
|---|---|
| [distribuicao_heart.ipynb](heart/notebooks/distribuicao_heart.ipynb) | distribuições do Heart Failure Prediction |
| [resultados_arvore.ipynb](heart/notebooks/resultados_arvore.ipynb) | resultados da árvore de decisão |
| [comparacao_modelos.ipynb](heart/notebooks/comparacao_modelos.ipynb) | árvore de decisão × XGBoost |
| [distribuicao_fifa21.ipynb](fifa21/notebooks/distribuicao_fifa21.ipynb) | distribuições interativas dos jogadores do FIFA 21 |
| [goleiros_fifa21.ipynb](fifa21/notebooks/goleiros_fifa21.ipynb) | distribuições dos goleiros do FIFA 21 |
| [jogadores_linha_fifa21.ipynb](fifa21/notebooks/jogadores_linha_fifa21.ipynb) | distribuições dos jogadores de linha do FIFA 21 |
| [manipulacao_fifa21.ipynb](fifa21/notebooks/manipulacao_fifa21.ipynb) | conversão, limpeza e preparação do FIFA 21 para modelagem |
| [manipulacao_goleiros_fifa21.ipynb](fifa21/notebooks/manipulacao_goleiros_fifa21.ipynb) | preparação dos goleiros do FIFA 21 para modelagem |
| [manipulacao_jogadores_linha_fifa21.ipynb](fifa21/notebooks/manipulacao_jogadores_linha_fifa21.ipynb) | preparação dos jogadores de linha do FIFA 21 para modelagem |
| [distribuicao_dados.ipynb](student_depression/notebooks/distribuicao_dados.ipynb) | distribuições do Student Depression Detection Dataset |

O CSV do Student Depression não está no repositório. Para rodar o notebook, coloque-o em `student_depression/data/Student_Depression_Dataset.csv`.
