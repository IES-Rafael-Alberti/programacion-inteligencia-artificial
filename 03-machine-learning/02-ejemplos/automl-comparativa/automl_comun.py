#!/usr/bin/env python
"""
Comparación didáctica de APIs de AutoML sobre `load_diabetes`.

Cada rama importa solo sus dependencias, por lo que puede ejecutarse en kernels
separados sin mezclar paquetes incompatibles. El objetivo es mostrar cómo se
expresa el mismo protocolo antifuga en cada herramienta, no publicar un ranking
de rendimiento.

Protocolo común:
  - Dataset: sklearn.datasets.load_diabetes (regresión).
  - Split determinista: ~60 % entrenamiento / 20 % validación / 20 % test.
  - Métrica externa: MAE (mean_absolute_error de sklearn).
  - El test no interviene en la búsqueda, selección ni ajuste de hiperparámetros.
  - Por defecto solo se imprime MAE en validación; usar --test-final para ver
    el MAE de test una vez cerradas las decisiones.
"""

from __future__ import annotations

import argparse
import tempfile

import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

SEED = 42
TEST_SIZE = 0.20
VAL_SIZE = 0.25  # Sobre el bloque entrenamiento+validación -> ~20 % del total


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="AutoML comparativo sobre load_diabetes. "
        "Por defecto solo se reporta MAE en validación."
    )
    parser.add_argument(
        "rama",
        choices=["baseline", "pycaret", "flaml", "optuna", "autogluon"],
        help="Herramienta a ejecutar. Cada rama usa imports aislados.",
    )
    parser.add_argument(
        "--test-final",
        action="store_true",
        help="Evalúa también en el conjunto de test. "
        "Úsalo solo después de cerrar decisiones de modelo.",
    )
    parser.add_argument(
        "--seed", type=int, default=SEED, help="Semilla para reproducibilidad."
    )
    parser.add_argument(
        "--time-budget",
        type=int,
        default=30,
        help="Presupuesto de tiempo en segundos para FLAML y AutoGluon.",
    )
    parser.add_argument(
        "--trials",
        type=int,
        default=20,
        help="Número de trials para Optuna.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Muestra información adicional de cada herramienta.",
    )
    return parser


def cargar_datos(seed: int = SEED):
    """Devuelve X_train, X_val, X_test, y_train, y_val, y_test deterministas."""
    # Evitar el escalado por defecto del dataset completo antes de partirlo.
    X, y = load_diabetes(return_X_y=True, scaled=False)
    X_ent, X_test, y_ent, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=seed
    )
    X_train, X_val, y_train, y_val = train_test_split(
        X_ent, y_ent, test_size=VAL_SIZE, random_state=seed
    )
    print(
        f"Tamaños: train={len(y_train)}, val={len(y_val)}, test={len(y_test)}"
    )
    return X_train, X_val, X_test, y_train, y_val, y_test


def _reportar(y_true, y_pred, conjunto: str) -> float:
    mae = mean_absolute_error(y_true, y_pred)
    print(f"MAE {conjunto}: {mae:.3f}")
    return mae


def _df(X, y, columnas):
    df = pd.DataFrame(X, columns=columnas)
    df["target"] = y
    return df


# --------------------------------------------------------------------------- #
# Baseline: DummyRegressor (mediana). Sirve de referencia para todas las RAMAS.
# --------------------------------------------------------------------------- #
def ejecutar_baseline(
    X_train, y_train, X_val, y_val, X_test, y_test, *, test_final: bool
):
    model = DummyRegressor(strategy="median")
    model.fit(X_train, y_train)
    _reportar(y_val, model.predict(X_val), "validación")
    if test_final:
        _reportar(y_test, model.predict(X_test), "test")
    return model


# --------------------------------------------------------------------------- #
# PyCaret: entorno aislado ud3-pycaret. La validación actúa como holdout fijo;
# compare_models con cross_validation=False la usa para ordenar candidatos.
# --------------------------------------------------------------------------- #
def ejecutar_pycaret(
    X_train, y_train, X_val, y_val, X_test, y_test, *, seed, test_final, verbose
):
    try:
        from pycaret.regression import (
            compare_models,
            predict_model,
            setup,
        )
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "PyCaret no está disponible en este entorno. "
            "Ejecuta la rama en el entorno ud3-pycaret."
        ) from exc

    columnas = [f"f{i}" for i in range(X_train.shape[1])]
    train_df = _df(X_train, y_train, columnas)
    val_df = _df(X_val, y_val, columnas)
    test_df = _df(X_test, y_test, columnas)

    # El parámetro test_data de setup es el holdout de validación, NUNCA el test final.
    setup(
        data=train_df,
        target="target",
        test_data=val_df,
        session_id=seed,
        index=False,  # Evita conflictos de índices duplicados al concatenar train+val.
        verbose=verbose,
        html=False,
        log_experiment=False,
        n_jobs=1,
    )

    print("Comparando regresión lineal y Ridge con validación fija...")
    best = compare_models(
        cross_validation=False,
        n_select=1,
        include=["lr", "ridge"],
        sort="MAE",
        verbose=verbose,
        errors="raise",
    )

    print("Evaluando en validación (holdout de PyCaret):")
    pred_val = predict_model(best, data=val_df.drop(columns="target"), verbose=verbose)
    _reportar(val_df["target"], pred_val["prediction_label"], "validación")

    if test_final:
        print("Evaluación final en test (no participó en la búsqueda):")
        pred_test = predict_model(best, data=test_df.drop(columns="target"), verbose=verbose)
        _reportar(test_df["target"], pred_test["prediction_label"], "test")

    return best


# --------------------------------------------------------------------------- #
# FLAML: entorno aislado ud3-flaml. Validación explícita y eval_method='holdout'.
# --------------------------------------------------------------------------- #
def ejecutar_flaml(
    X_train, y_train, X_val, y_val, X_test, y_test, *, seed, time_budget, test_final, verbose
):
    try:
        from flaml import AutoML
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "FLAML no está disponible en este entorno. "
            "Ejecuta la rama en el entorno ud3-flaml."
        ) from exc

    automl = AutoML()
    settings = {
        "X_train": X_train,
        "y_train": y_train,
        "X_val": X_val,
        "y_val": y_val,
        "eval_method": "holdout",
        "task": "regression",
        "metric": "mae",
        "time_budget": time_budget,
        "seed": seed,
        "n_jobs": 1,
        "retrain_full": False,
        "verbose": int(verbose),
        # Solo estimadores de sklearn para mantener la comparación ligera y offline.
        "estimator_list": ["rf", "extra_tree"],
    }
    print(f"Ajustando FLAML con time_budget={time_budget}s...")
    automl.fit(**settings)

    print(f"Mejor estimador FLAML: {automl.best_estimator}")
    _reportar(y_val, automl.predict(X_val), "validación")
    if test_final:
        _reportar(y_test, automl.predict(X_test), "test")
    return automl


# --------------------------------------------------------------------------- #
# Optuna: búsqueda explícita de hiperparámetros sobre pipeline escala + Ridge.
# --------------------------------------------------------------------------- #
def ejecutar_optuna(
    X_train, y_train, X_val, y_val, X_test, y_test, *, seed, trials, test_final, verbose
):
    try:
        import optuna
        from sklearn.linear_model import Ridge
        from sklearn.pipeline import Pipeline
        from sklearn.preprocessing import StandardScaler
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "Optuna no está disponible en este entorno. "
            "Instálala en un entorno aislado antes de ejecutar esta rama."
        ) from exc

    optuna.logging.set_verbosity(
        optuna.logging.INFO if verbose else optuna.logging.WARNING
    )

    def objective(trial):
        alpha = trial.suggest_float("alpha", 1e-3, 1e3, log=True)
        pipe = Pipeline(
            [
                ("scaler", StandardScaler()),
                ("ridge", Ridge(alpha=alpha, random_state=seed)),
            ]
        )
        pipe.fit(X_train, y_train)
        return mean_absolute_error(y_val, pipe.predict(X_val))

    sampler = optuna.samplers.TPESampler(seed=seed)
    study = optuna.create_study(direction="minimize", sampler=sampler)
    print(f"Ejecutando {trials} trials de Optuna...")
    study.optimize(objective, n_trials=trials)

    print(f"Mejor alpha: {study.best_params['alpha']:.4f}")
    best_alpha = study.best_params["alpha"]

    # Para la evaluación de validación se entrena en train, igual que en la búsqueda.
    pipe_val = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("ridge", Ridge(alpha=best_alpha, random_state=seed)),
        ]
    )
    pipe_val.fit(X_train, y_train)
    _reportar(y_val, pipe_val.predict(X_val), "validación")

    if test_final:
        _reportar(y_test, pipe_val.predict(X_test), "test")

    return study


# --------------------------------------------------------------------------- #
# AutoGluon: entorno aislado propio. tuning_data = validación; sin bagging ni
# stacking bajo este protocolo. El MAE se recalcula fuera con sklearn.
# --------------------------------------------------------------------------- #
def ejecutar_autogluon(
    X_train, y_train, X_val, y_val, X_test, y_test, *, seed, time_budget, test_final, verbose
):
    try:
        from autogluon.tabular import TabularPredictor
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "AutoGluon no está disponible en este entorno. "
            "Instálalo en un entorno aislado antes de ejecutar esta rama."
        ) from exc

    columnas = [f"f{i}" for i in range(X_train.shape[1])]
    train_df = _df(X_train, y_train, columnas)
    val_df = _df(X_val, y_val, columnas)
    test_df = _df(X_test, y_test, columnas)

    with tempfile.TemporaryDirectory(prefix="autogluon_automl_comun_") as tmpdir:
        print(f"Entrenando AutoGluon (artefactos en {tmpdir})...")
        predictor = TabularPredictor(
            label="target",
            eval_metric="mean_absolute_error",
            path=tmpdir,
            verbosity=(2 if verbose else 0),
        ).fit(
            train_data=train_df,
            tuning_data=val_df,
            presets="medium_quality",
            # Con tuning_data no se debe activar bagging ni stacking en este protocolo.
            auto_stack=False,
            num_bag_folds=0,
            num_stack_levels=0,
            fit_weighted_ensemble=False,
            # Lista reducida de modelos base para acotar tiempo y recursos.
            hyperparameters={
                "RF": {"n_estimators": 50},
                "XT": {"n_estimators": 50},
            },
            time_limit=time_budget,
            num_cpus=1,
            num_gpus=0,
        )

        pred_val = predictor.predict(val_df.drop(columns="target"))
        _reportar(val_df["target"], pred_val, "validación")

        if test_final:
            pred_test = predictor.predict(test_df.drop(columns="target"))
            _reportar(test_df["target"], pred_test, "test")

    # Los artefactos se eliminan al salir del contexto temporal.


# --------------------------------------------------------------------------- #
# Entrada principal
# --------------------------------------------------------------------------- #
def main(argv=None):
    args = _parser().parse_args(argv)
    X_train, X_val, X_test, y_train, y_val, y_test = cargar_datos(args.seed)

    if args.rama == "baseline":
        ejecutar_baseline(
            X_train, y_train, X_val, y_val, X_test, y_test, test_final=args.test_final
        )
        return

    common_kwargs = {
        "seed": args.seed,
        "test_final": args.test_final,
        "verbose": args.verbose,
    }

    if args.rama == "optuna":
        kwargs = {**common_kwargs, "trials": args.trials}
    elif args.rama == "pycaret":
        kwargs = common_kwargs
    else:
        kwargs = {**common_kwargs, "time_budget": args.time_budget}

    dispatch = {
        "pycaret": ejecutar_pycaret,
        "flaml": ejecutar_flaml,
        "optuna": ejecutar_optuna,
        "autogluon": ejecutar_autogluon,
    }

    dispatch[args.rama](
        X_train, y_train, X_val, y_val, X_test, y_test, **kwargs
    )


if __name__ == "__main__":
    main()
