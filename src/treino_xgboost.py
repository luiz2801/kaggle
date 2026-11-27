"""Treina um XGBoost para prever HeartDisease.

Usa a mesma divisão (20% para teste), os mesmos folds e o mesmo pré-processamento
de treino_modelo.py, para que os dois modelos sejam comparáveis.

Regras anti-leakage:
1. O teste é separado antes de qualquer estatística ser calculada.
2. Imputação e codificação ficam dentro do Pipeline: na validação cruzada, são
   ajustadas só nos folds de treino e apenas aplicadas no fold de validação.
3. Os hiperparâmetros, inclusive o número de árvores, são escolhidos só pela
   validação cruzada no treino.
4. O teste é usado uma única vez, na avaliação final.
"""

import joblib
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
)
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from xgboost import XGBClassifier

from treino_modelo import MODELOS, SEED, criar_pipeline, dividir_dados


def criar_pipeline_xgboost():
    preprocessamento = criar_pipeline()["preprocessamento"]
    xgboost = XGBClassifier(
        objective="binary:logistic",
        eval_metric="logloss",
        random_state=SEED,
        n_jobs=1,  # o paralelismo fica no GridSearchCV
    )
    return Pipeline([("preprocessamento", preprocessamento), ("xgboost", xgboost)])


def criar_busca():
    grade = {
        "xgboost__n_estimators": [100, 200, 400],
        "xgboost__learning_rate": [0.01, 0.03, 0.1],
        "xgboost__max_depth": [2, 3, 4],
        "xgboost__min_child_weight": [1, 5],
        "xgboost__subsample": [0.8, 1.0],
        "xgboost__colsample_bytree": [0.8, 1.0],
    }
    return GridSearchCV(
        criar_pipeline_xgboost(),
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
        modelo["xgboost"].feature_importances_,
        index=modelo["preprocessamento"].get_feature_names_out(),
    ).sort_values(ascending=False)
    print("\nImportância das features (ganho):")
    print(importancias.round(3).to_string())

    joblib.dump(modelo, MODELOS / "modelo_xgboost.joblib")
    print("\nModelo salvo em models/modelo_xgboost.joblib")


if __name__ == "__main__":
    main()
