"""Treina uma árvore de decisão para prever HeartDisease.

Regras anti-leakage:
1. O teste (20%) é separado antes de qualquer estatística ser calculada.
2. Imputação e codificação ficam dentro do Pipeline: na validação cruzada, são
   ajustadas só nos folds de treino e apenas aplicadas no fold de validação.
3. Os hiperparâmetros são escolhidos só pela validação cruzada no treino.
4. O teste é usado uma única vez, na avaliação final.
"""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
)
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder
from sklearn.tree import DecisionTreeClassifier

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "data" / "heart.csv"
MODELOS = RAIZ / "models"
ALVO = "HeartDisease"
SEED = 42
CATEGORICAS = ["Sex", "ChestPainType", "RestingECG", "ExerciseAngina", "ST_Slope"]


def imputador(estrategia):
    """Converte zeros (fisicamente impossíveis) em ausentes e imputa."""
    zero_para_nan = FunctionTransformer(
        pd.DataFrame.replace,
        kw_args={"to_replace": 0, "value": np.nan},
        feature_names_out="one-to-one",
    )
    return Pipeline([
        ("zero_para_nan", zero_para_nan),
        ("imputar", SimpleImputer(strategy=estrategia)),
    ])


def criar_pipeline():
    preprocessamento = ColumnTransformer(
        [
            ("pressao", imputador("median"), ["RestingBP"]),
            ("colesterol", imputador("mean"), ["Cholesterol"]),
            ("categoricas", OneHotEncoder(drop="if_binary", handle_unknown="ignore"), CATEGORICAS),
        ],
        remainder="passthrough",  # Age, FastingBS, MaxHR e Oldpeak
        verbose_feature_names_out=False,
    )
    return Pipeline([
        ("preprocessamento", preprocessamento),
        ("arvore", DecisionTreeClassifier(random_state=SEED)),
    ])


def dividir_dados():
    df = pd.read_csv(DADOS)
    # Linhas repetidas poderiam cair no treino e no teste ao mesmo tempo
    df = df.drop_duplicates()

    X, y = df.drop(columns=ALVO), df[ALVO]
    return train_test_split(X, y, test_size=0.2, stratify=y, random_state=SEED)


def criar_busca():
    grade = {
        "arvore__criterion": ["gini", "entropy"],
        "arvore__max_depth": [3, 4, 5, 6, 8, None],
        "arvore__min_samples_leaf": [1, 5, 10, 20],
        "arvore__ccp_alpha": [0.0, 0.001, 0.005, 0.01],
    }
    return GridSearchCV(
        criar_pipeline(),
        grade,
        cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED),
        scoring=["roc_auc", "accuracy", "precision", "recall", "f1"],
        refit="roc_auc",
        return_train_score=True,
        n_jobs=-1,
    )


def main():
    X_treino, X_teste, y_treino, y_teste = dividir_dados()
    print(f"Treino: {len(X_treino)} | Teste: {len(X_teste)}")

    busca = criar_busca()
    busca.fit(X_treino, y_treino)

    print(f"\nMelhores hiperparâmetros: {busca.best_params_}")
    print("\nValidação cruzada (5 folds) do melhor modelo:")
    i = busca.best_index_
    for metrica in busca.scoring:
        media = busca.cv_results_[f"mean_test_{metrica}"][i]
        desvio = busca.cv_results_[f"std_test_{metrica}"][i]
        treino = busca.cv_results_[f"mean_train_{metrica}"][i]
        print(f"  {metrica:<9} validação {media:.3f} ± {desvio:.3f} | treino {treino:.3f}")

    modelo = busca.best_estimator_  # já reajustado em todo o treino
    previsto = modelo.predict(X_teste)
    probabilidade = modelo.predict_proba(X_teste)[:, 1]

    print("\nAvaliação final no teste:")
    print(f"  accuracy {accuracy_score(y_teste, previsto):.3f}")
    print(f"  roc_auc  {roc_auc_score(y_teste, probabilidade):.3f}")
    print("\n" + classification_report(y_teste, previsto, digits=3))
    print("Matriz de confusão (linhas = real, colunas = previsto):")
    print(confusion_matrix(y_teste, previsto))

    importancias = pd.Series(
        modelo["arvore"].feature_importances_,
        index=modelo["preprocessamento"].get_feature_names_out(),
    ).sort_values(ascending=False)
    print("\nImportância das features:")
    print(importancias[importancias > 0].round(3).to_string())

    joblib.dump(modelo, MODELOS / "modelo_arvore.joblib")
    print("\nModelo salvo em models/modelo_arvore.joblib")


if __name__ == "__main__":
    main()
