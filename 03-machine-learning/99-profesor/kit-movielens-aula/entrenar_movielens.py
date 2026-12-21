#!/usr/bin/env python3
"""Modelo temporal MovieLens: dos ajustes secuenciales, sin ajuste conjunto."""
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


def clip(value):
    return max(0.5, min(5.0, value))


def metrics():
    return {"recuento": 0, "base_pelicula": [0.0, 0.0],
            "modelo": [0.0, 0.0]}


def record(group, rating, base, model):
    group["recuento"] += 1
    for name, prediction in (("base_pelicula", base), ("modelo", model)):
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
    movies, users = {}, {}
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
    train_seen = 0
    for user, movie, rating, timestamp in rows(path):
        if timestamp < CUT_VAL:
            train_seen += 1
            add(users, user, rating - estimate(movies, movie, mean))
    if train_seen != counts["train"]:
        raise ValueError("El contenido de entrenamiento cambió entre pasadas")
    fit_seconds = time.perf_counter() - start
    start = time.perf_counter()
    groups = {name: metrics() for name in ("global", "usuario_con_historial", "usuario_sin_historial")}
    for user, movie, rating, timestamp in rows(path):
        if CUT_VAL <= timestamp < CUT_TEST:
            base = clip(estimate(movies, movie, mean))
            model = clip(estimate(movies, movie, mean) + estimate(users, user, 0.0))
            record(groups["global"], rating, base, model)
            name = "usuario_con_historial" if user in users else "usuario_sin_historial"
            record(groups[name], rating, base, model)
    if groups["global"]["recuento"] != counts["validacion"]:
        raise ValueError("El contenido de validación cambió entre pasadas")
    return {
        "entorno": {"python": platform.python_version(), "sistema_operativo": platform.platform()},
        "protocolo": {"corte_validacion_utc": CUT_VAL, "corte_test_utc": CUT_TEST,
                      "lambda_pelicula": LAMBDA, "lambda_usuario": LAMBDA,
                      "ajuste": "dos ajustes secuenciales"},
        "segundos": {"ajuste": fit_seconds,
                     "validacion": time.perf_counter() - start},
        "recuentos": counts,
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
    print("Autoprueba superada: cortes, test excluido, grupos y fallbacks.")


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
