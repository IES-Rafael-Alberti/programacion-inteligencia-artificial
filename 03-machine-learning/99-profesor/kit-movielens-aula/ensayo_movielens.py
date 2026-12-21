#!/usr/bin/env python3
"""Ensayo temporal de MovieLens; únicamente biblioteca estándar."""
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


def rows(path):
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
                        rating = float(rating)
                        if not math.isfinite(rating):
                            raise ValueError("valoración no finita")
                        yield int(user), int(movie), rating, int(timestamp)
                    except (ValueError, TypeError) as exc:
                        raise ValueError("Fila {} inválida: {}".format(line, exc)) from exc


def add(stats, key, rating):
    if key in stats:
        stats[key][0] += rating
        stats[key][1] += 1
    else:
        stats[key] = [rating, 1]


def estimate(stats, key, global_mean):
    total, count = stats.get(key, (0.0, 0))
    return (total + 10 * global_mean) / (count + 10)


def run(path):
    start = time.perf_counter()
    users, movies = {}, {}
    counts = {"train": 0, "validacion": 0, "test": 0}
    total = 0.0
    for user, movie, rating, timestamp in rows(path):
        if timestamp < CUT_VAL:
            counts["train"] += 1
            total += rating
            add(users, user, rating)
            add(movies, movie, rating)
        elif timestamp < CUT_TEST:
            counts["validacion"] += 1
        else:
            counts["test"] += 1
    if not counts["train"] or not counts["validacion"]:
        raise ValueError("Se necesita al menos una valoración de entrenamiento y otra de validación")
    mean = total / counts["train"]
    errors = [0.0, 0.0, 0.0]
    cold = 0
    validation_seen = 0
    for user, movie, rating, timestamp in rows(path):
        if CUT_VAL <= timestamp < CUT_TEST:
            validation_seen += 1
            cold += user not in users
            predictions = (mean, estimate(users, user, mean), estimate(movies, movie, mean))
            for i, prediction in enumerate(predictions):
                errors[i] += (rating - prediction) ** 2
    if validation_seen != counts["validacion"]:
        raise ValueError("El contenido de validación cambió entre pasadas")
    return {
        "python": platform.python_version(),
        "sistema_operativo": platform.platform(),
        "segundos": round(time.perf_counter() - start, 3),
        "recuentos": counts,
        "validacion_usuarios_sin_historial": cold,
        "rmse_validacion": dict(zip(
            ("media_global", "media_usuario", "media_pelicula"),
            (math.sqrt(error / validation_seen) for error in errors))),
        "predicciones_test": 0,
    }


def self_test():
    # Incluye los segundos justo anteriores y los instantes exactos de ambos cortes.
    data = ("userId,movieId,rating,timestamp\n"
            "1,1,4,1640995199\n"
            "2,2,2,1640995200\n"
            "1,1,4,1672531199\n"
            "3,3,1,1672531200\n")
    with tempfile.TemporaryDirectory() as directory:
        path = os.path.join(directory, "fixture.zip")
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("ml-32m/ratings.csv", data)
        result = run(path)
    assert result["recuentos"] == {"train": 1, "validacion": 2, "test": 1}
    assert result["validacion_usuarios_sin_historial"] == 1
    assert estimate({}, 9, 4.0) == 4.0
    assert estimate({1: [2.0, 1]}, 1, 4.0) == 42.0 / 11
    assert all(abs(value - math.sqrt(2)) < 1e-12
               for value in result["rmse_validacion"].values())
    assert result["predicciones_test"] == 0
    print("Autoprueba superada: cortes UTC, fallback y test sin predicciones.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--self-test", action="store_true")
    group.add_argument("--dataset", help="Ruta al ZIP original")
    parser.add_argument("--output", default="resultado.json", help="Nuevo JSON de salida")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        else:
            # La creación exclusiva evita sobrescribir una ejecución anterior.
            with open(args.output, "x", encoding="utf-8") as output:
                try:
                    result = run(args.dataset)
                    json.dump(result, output, ensure_ascii=False, indent=2)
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
