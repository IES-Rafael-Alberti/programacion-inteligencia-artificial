#!/usr/bin/env python3
"""Modelo temporal MovieLens: dos ajustes secuenciales con residuos leave-one-out.

Corrección de la autoetiqueta detectada en la revisión del 22/12/2026: el
residuo de cada valoración de entrenamiento —de donde sale el ajuste por
usuario— se calcula contra la media de su película y la media global SIN la
propia observación (leave-one-out por fila). La versión anterior incluía la
propia valoración en ambas medias: cada ejemplo contribuía a la característica
que pretende explicar.

Qué hace y qué no:
- Los agregados totales de película y la media global se calculan solo con
  entrenamiento y quedan congelados: no se actualizan con validación ni con
  test, y se usan tal cual para predecir la validación.
- El leave-one-out por fila NO es cronológico: cada fila usa el resto de las
  filas del MISMO entrenamiento, incluidas valoraciones posteriores a la suya.
  No es una simulación histórica y no sustituye al corte temporal.
- El ajuste de usuario agrega residuos leave-one-out de entrenamiento y solo se
  aplica a filas de validación, nunca a las filas de train que lo generaron.
- La clasificación con/sin historial separa usuarios vistos en entrenamiento
  de perfiles disponibles: un usuario visto sin residuo computable (p. ej.
  entrenamiento de una sola fila) cuenta como con_historial y recibe ajuste
  neutro; el usuario no visto también recibe ajuste neutro.
- Casos borde sin inventar datos: película con una sola observación decae en
  la media global leave-one-out (peso propio nulo); entrenamiento de una sola
  fila no tiene media global leave-one-out definida y esas filas se contabilizan
  en "filas_sin_estimacion_loo" sin fabricar residuos.
- Del ZIP se leen las mismas marcas temporales; de las filas de test solo se
  usa la marca temporal para el recuento: sus valoraciones no se interpretan
  (una fila de test con un valor no numérico no provoca error) y no hay
  predicciones de test.
"""
import argparse
import csv
import io
import json
import math
import os
import platform
import sys
import tempfile
import time
import zipfile

CUT_VAL = 1640995200
CUT_TEST = 1672531200
HEADER = ["userId", "movieId", "rating", "timestamp"]
LAMBDA = 10


def rows(path):
    """No interpreta la etiqueta de test; solo lee su marca temporal."""
    with zipfile.ZipFile(path) as archive:
        names = [name for name in archive.namelist()
                 if name == "ratings.csv" or name.endswith("/ratings.csv")]
        if len(names) != 1:
            raise ValueError("El ZIP debe contener exactamente un ratings.csv")
        with archive.open(names[0]) as raw:
            with io.TextIOWrapper(raw, encoding="utf-8", newline="") as text:
                reader = csv.reader(text)
                if next(reader, None) != HEADER:
                    raise ValueError("Cabecera inesperada en ratings.csv")
                for line, row in enumerate(reader, 2):
                    try:
                        user, movie, rating, timestamp = row
                        timestamp = int(timestamp)
                        if timestamp >= CUT_TEST:
                            yield None, None, None, timestamp
                            continue
                        rating = float(rating)
                        if not math.isfinite(rating):
                            raise ValueError("valoración no finita")
                        yield int(user), int(movie), rating, timestamp
                    except (ValueError, TypeError) as exc:
                        raise ValueError("Fila {} inválida: {}".format(line, exc)) from exc


def add(stats, key, value):
    if key in stats:
        stats[key][0] += value
        stats[key][1] += 1
    else:
        stats[key] = [value, 1]


def estimate(stats, key, prior):
    total, count = stats.get(key, (0.0, 0))
    return (total + LAMBDA * prior) / (count + LAMBDA)


def loo_estimates(movie_sum, movie_count, rating, global_sum, global_n):
    """Medias de película y global excluyendo la propia fila, o None.

    Devuelve (media_global_loo, estimacion_pelicula_loo), con la película
    suavizada hacia la media global leave-one-out. Con una sola observación de
    la película el numerador de la película es cero y la estimación decae en el
    prior global (peso propio nulo). Si el entrenamiento tiene una sola fila,
    la media global sin la propia fila es 0/0 y no se fabrica valor: devuelve
    None y el llamador contabiliza la fila sin estimación.
    """
    if global_n - 1 <= 0:
        return None
    prior = (global_sum - rating) / (global_n - 1)
    movie_est = ((movie_sum - rating) + LAMBDA * prior) / ((movie_count - 1) + LAMBDA)
    return prior, movie_est


def clip(value):
    return max(0.5, min(5.0, value))


def metrics():
    return {"recuento": 0, "base_pelicula": [0.0, 0.0],
            "modelo": [0.0, 0.0]}


def metrics_loo():
    return {"recuento": 0, "media_global_loo": [0.0, 0.0],
            "base_pelicula_loo": [0.0, 0.0]}


def record(group, rating, predictions):
    group["recuento"] += 1
    for name, prediction in predictions.items():
        error = rating - prediction
        group[name][0] += error * error
        group[name][1] += abs(error)


def finish(group):
    count = group["recuento"]
    return {"recuento": count, **{
        name: {"rmse": math.sqrt(values[0] / count) if count else None,
               "mae": values[1] / count if count else None}
        for name, values in group.items() if name != "recuento"}}


def run(path):
    start = time.perf_counter()
    movies = {}
    counts = {"train": 0, "validacion": 0, "test": 0}
    total = 0.0
    for user, movie, rating, timestamp in rows(path):
        if timestamp < CUT_VAL:
            counts["train"] += 1
            total += rating
            add(movies, movie, rating)
        elif timestamp < CUT_TEST:
            counts["validacion"] += 1
        else:
            counts["test"] += 1
    if not counts["train"] or not counts["validacion"]:
        raise ValueError("Se necesita al menos una valoración de entrenamiento y otra de validación")
    mean = total / counts["train"]
    seen_users = set()
    users = {}
    loo = metrics_loo()
    sin_estimacion_loo = 0
    train_seen = 0
    for user, movie, rating, timestamp in rows(path):
        if timestamp >= CUT_VAL:
            continue
        train_seen += 1
        seen_users.add(user)
        entry = movies[movie]
        pair = loo_estimates(entry[0], entry[1], rating, total, counts["train"])
        if pair is None:
            sin_estimacion_loo += 1
            continue
        prior_loo, movie_loo = pair
        # Residuo sin recortar: el ajuste de usuario aprende de la diferencia
        # en escala original; el recorte se aplica solo al predecir.
        add(users, user, rating - movie_loo)
        record(loo, rating, {"media_global_loo": clip(prior_loo),
                             "base_pelicula_loo": clip(movie_loo)})
    if train_seen != counts["train"]:
        raise ValueError("El contenido de entrenamiento cambió entre pasadas")
    if loo["recuento"] + sin_estimacion_loo != counts["train"]:
        raise ValueError("Recuento leave-one-out inconsistente")
    fit_seconds = time.perf_counter() - start
    start = time.perf_counter()
    groups = {name: metrics() for name in ("global", "usuario_con_historial", "usuario_sin_historial")}
    for user, movie, rating, timestamp in rows(path):
        if CUT_VAL <= timestamp < CUT_TEST:
            base = clip(estimate(movies, movie, mean))
            # estimate(users, user, 0.0) es neutro (0.0) tanto para el usuario
            # no visto como para el visto sin perfil computable.
            model = clip(estimate(movies, movie, mean) + estimate(users, user, 0.0))
            record(groups["global"], rating, {"base_pelicula": base, "modelo": model})
            name = "usuario_con_historial" if user in seen_users else "usuario_sin_historial"
            record(groups[name], rating, {"base_pelicula": base, "modelo": model})
    if groups["global"]["recuento"] != counts["validacion"]:
        raise ValueError("El contenido de validación cambió entre pasadas")
    ajuste_usuario = {
        "metodo": "leave-one-out por fila: media de película y media global sin la propia valoración",
        "filas_loo": loo["recuento"],
        "filas_sin_estimacion_loo": sin_estimacion_loo,
        "usuarios_vistos_entrenamiento": len(seen_users),
        "perfiles_usuario": len(users),
    }
    return {
        "entorno": {"python": platform.python_version(), "sistema_operativo": platform.platform()},
        "protocolo": {"corte_validacion_utc": CUT_VAL, "corte_test_utc": CUT_TEST,
                      "lambda_pelicula": LAMBDA, "lambda_usuario": LAMBDA,
                      "ajuste": "dos ajustes secuenciales",
                      "residuos_usuario": "leave-one-out por fila: excluye la propia valoración de la media de película y de la global",
                      "cronologia_residuos": "no cronológico: cada fila usa el resto del entrenamiento, incluidas filas posteriores",
                      "perfiles": "congelados: calculados solo con entrenamiento, sin actualizar con validación ni test",
                      "lectura_test": "solo la marca temporal para el recuento; las valoraciones de test no se interpretan"},
        "segundos": {"ajuste": fit_seconds,
                     "validacion": time.perf_counter() - start},
        "recuentos": counts,
        "ajuste_usuario": ajuste_usuario,
        "entrenamiento_loo": finish(loo),
        "validacion": {name: finish(group) for name, group in groups.items()},
        "predicciones_test": 0,
    }


def self_test():
    data = ("userId,movieId,rating,timestamp\n"
            "1,1,5,1640995199\n"
            "2,2,1,1640995198\n"
            "1,1,5,1640995200\n"
            "3,1,4,1672531199\n"
            "1,99,4,1640995201\n"
            "3,99,2,1640995202\n"
            "ignored,ignored,NOT_A_LABEL,1672531200\n")
    with tempfile.TemporaryDirectory() as directory:
        path = os.path.join(directory, "fixture.zip")
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("ml-32m/ratings.csv", data)
        result = run(path)
        groups = result["validacion"]
        assert result["recuentos"] == {"train": 2, "validacion": 4, "test": 1}
        assert [groups[n]["recuento"] for n in ("global", "usuario_con_historial", "usuario_sin_historial")] == [4, 2, 2]
        assert groups["usuario_sin_historial"]["modelo"] == groups["usuario_sin_historial"]["base_pelicula"]
        assert groups["usuario_con_historial"]["modelo"] != groups["usuario_con_historial"]["base_pelicula"]
        assert abs(estimate({1: [5.0, 1]}, 1, 3.0) - 35 / 11) < 1e-12
        assert abs(estimate({1: [5 - 35 / 11, 1]}, 1, 0.0) - 20 / 121) < 1e-12
        assert estimate({}, 1, 3.0) == 3.0
        assert clip(0) == 0.5 and clip(6) == 5.0
        assert finish(metrics())["modelo"] == {"rmse": None, "mae": None}
        assert result["predicciones_test"] == 0
        # Leave-one-out: la propia fila no entra en película ni en global.
        assert loo_estimates(5.0, 1, 5.0, 6.0, 2) == (1.0, 1.0)
        assert abs(loo_estimates(9.0, 2, 5.0, 6.0, 2)[1] - 14 / 11) < 1e-12
        assert loo_estimates(4.0, 1, 4.0, 4.0, 1) is None
        ajuste = result["ajuste_usuario"]
        assert ajuste["filas_loo"] == 2 and ajuste["filas_sin_estimacion_loo"] == 0
        assert ajuste["usuarios_vistos_entrenamiento"] == 2 and ajuste["perfiles_usuario"] == 2
        assert result["entrenamiento_loo"]["recuento"] == 2
        assert "leave-one-out" in result["protocolo"]["residuos_usuario"]
        assert "solo la marca temporal" in result["protocolo"]["lectura_test"]
    print("Autoprueba superada: cortes, test sin etiquetas, LOO, grupos y fallbacks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--self-test", action="store_true")
    group.add_argument("--dataset", help="Ruta al ZIP original")
    parser.add_argument("--output", default="resultado-modelo.json", help="Nuevo JSON de salida")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        else:
            with open(args.output, "x", encoding="utf-8") as output:
                try:
                    result = run(args.dataset)
                    json.dump(result, output, ensure_ascii=False, indent=2, allow_nan=False)
                    output.write("\n")
                except (Exception, KeyboardInterrupt):
                    output.close()
                    os.remove(args.output)
                    raise
            print("Resultado guardado en {}".format(args.output))
    except KeyboardInterrupt:
        print("Ensayo interrumpido.", file=sys.stderr)
        return 130
    except (OSError, ValueError, zipfile.BadZipFile, csv.Error, AssertionError) as exc:
        print("Error: {}".format(exc or "autoprueba fallida"), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
