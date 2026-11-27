# Kaggle

Análise exploratória e modelos de classificação para o dataset [Heart Failure Prediction](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction) (fedesoriano), além de uma análise do Student Depression Detection Dataset.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| [data/](data/) | `heart.csv` |
| [src/](src/) | download dos dados e treino dos modelos |
| [notebooks/](notebooks/) | análises e resultados |
| [models/](models/) | modelos treinados (`.joblib`) |
| [docs/](docs/) | [dicionário de dados](docs/dicionario_de_dados.md) |

## Como rodar

Testado com Python 3.14.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/treino_modelo.py    # árvore de decisão
python src/treino_xgboost.py   # XGBoost
```

Rode os notebooks a partir da pasta `notebooks/`.

| Notebook | Conteúdo |
|---|---|
| `distribuicao_heart.ipynb` | distribuições do Heart Failure Prediction |
| `resultados_arvore.ipynb` | resultados da árvore de decisão |
| `comparacao_modelos.ipynb` | árvore de decisão × XGBoost |
| `distribuicao_dados.ipynb` | distribuições do Student Depression Detection Dataset |

O CSV do Student Depression não está no repositório. Para rodar `distribuicao_dados.ipynb`, coloque-o em `data/Student Depression Detection Dataset/Student_Depression_Dataset.csv`.
