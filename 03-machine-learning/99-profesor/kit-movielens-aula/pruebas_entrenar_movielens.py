#!/usr/bin/env python3
"""Pruebas sintéticas de entrenar_movielens.py (variante leave-one-out).

Comprueba con datos fabricados, sin usar el ZIP real ni datos de test:
- exclusión de la propia observación en la media de película y en la global,
- película con una sola observación (decae en el prior global leave-one-out),
- entrenamiento de una sola fila (sin estimación leave-one-out ni perfiles),
- usuario visto en entrenamiento sin perfil (ajuste neutro, grupo con_historial),
- usuario con varias filas de entrenamiento y de validación (perfil agregado
  y ajuste aplicado a todas sus filas de validación),
- etiqueta de test no numérica (ignorada: del test solo se lee la marca
  temporal y no provoca error),
- entrenamiento vacío (error explícito),
- las valoraciones de test no se interpretan ni entran en ningún cálculo,
- ningún fichero ajeno al ZIP sintético se abre (espionaje de io.open y
  builtins.open; el espionaje solo de builtins.open era vacuo porque zipfile
  abre el fichero por io.open, que no pasa por builtins.open; las aperturas
  de descriptores internos —p. ej. los pipes de subprocess en platform— se
  contabilizan aparte porque no son rutas),
- contraste numérico exacto frente a la variante antigua autoetiquetada.

Cada caso crea su ZIP sintético en una carpeta temporal que se elimina al
terminar el caso: las pruebas no dejan ficheros temporales.
"""
import builtins
import io
import math
import os
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import entrenar_movielens as modelo

FALLOS = []
SUPERADAS = 0


def comprobar(condicion, mensaje):
    global SUPERADAS
    if condicion:
        SUPERADAS += 1
    else:
        FALLOS.append(mensaje)
        print("FALLO: {}".format(mensaje))


def zip_sintetico(directory, data, nombre="fixture.zip"):
    path = os.path.join(directory, nombre)
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("ml-32m/ratings.csv", data)
    return path


def run_simple(data):
    """Ejecuta run() sobre un ZIP sintético en carpeta temporal eliminada al salir."""
    with tempfile.TemporaryDirectory() as directory:
        return modelo.run(zip_sintetico(directory, data))


def run_con_espionaje(data):
    """Ejecuta run() registrando cada ruta que abre el programa.

    Intercepta io.open y builtins.open: zipfile abre el ZIP por io.open, así
    que un espionaje solo de builtins.open no registraría ninguna apertura.
    """
    abiertos = []
    real_open = builtins.open
    real_io_open = io.open

    def espia(file, *args, **kwargs):
        if isinstance(file, int):
            abiertos.append("<descriptor>")  # pipe interno, no es una ruta
        else:
            abiertos.append(file if isinstance(file, str) else getattr(file, "name", "?"))
        return real_open(file, *args, **kwargs)

    builtins.open = espia
    io.open = espia
    try:
        with tempfile.TemporaryDirectory() as directory:
            fichero = zip_sintetico(directory, data)
            resultado = modelo.run(fichero)
    finally:
        builtins.open = real_open
        io.open = real_io_open
    return resultado, fichero, abiertos


# Caso mano a mano: LOO frente a la variante antigua autoetiquetada.
# Entrenamiento: usuarios 10 y 11 valoran la película 7 con 5 y 1; media global 3.
# Residuo LOO del usuario 10: prior global sin su fila = (6-5)/1 = 1; película
# sin su fila = (1 + 10*1)/11 = 1; residuo = 5 - 1 = 4. Ajuste = 4/11.
# La variante antigua habría usado el residual 5 - 3 = 2 (autoetiqueta).
DATA_LOO = (
    "userId,movieId,rating,timestamp\n"
    "10,7,5,1640995199\n"
    "11,7,1,1640995198\n"
    "10,7,5,1640995200\n"
    "12,3,3,1640995201\n"
    "13,7,5,1672531200\n"  # test: si se usara, cambiarían las medias
)

resultado, fichero, abiertos = run_con_espionaje(DATA_LOO)
grupos = resultado["validacion"]
comprobar(resultado["recuentos"] == {"train": 2, "validacion": 2, "test": 1},
          "recuentos del caso LOO")
con = grupos["usuario_con_historial"]
comprobar(abs(con["base_pelicula"]["rmse"] - 2.0) < 1e-12,
          "base de película sin la fila de test: RMSE 2.0 en con_historial")
comprobar(abs(con["modelo"]["rmse"] - 18 / 11) < 1e-12,
          "modelo con residuo LOO: RMSE 18/11, no el 20/11 autoetiquetado")
comprobar(abs(grupos["global"]["modelo"]["rmse"] - (18 / 11) / math.sqrt(2)) < 1e-12,
          "RMSE global del caso LOO con las dos filas de validación")
comprobar(grupos["usuario_sin_historial"]["modelo"] == grupos["usuario_sin_historial"]["base_pelicula"],
          "usuario sin historial: ajuste neutro")
ajuste = resultado["ajuste_usuario"]
comprobar(ajuste["filas_loo"] == 2 and ajuste["filas_sin_estimacion_loo"] == 0,
          "caso LOO: dos filas con estimación, ninguna sin ella")
comprobar(ajuste["usuarios_vistos_entrenamiento"] == 2 and ajuste["perfiles_usuario"] == 2,
          "caso LOO: dos usuarios vistos con perfil")
comprobar(resultado["predicciones_test"] == 0, "sin predicciones de test")
rutas = [ruta for ruta in abiertos if ruta != "<descriptor>"]
comprobar(len(abiertos) > 0 and len(rutas) > 0 and all(ruta == fichero for ruta in rutas),
          "espionaje (io.open y open): se registraron aperturas y solo se abrió "
          "el ZIP sintético, ningún fichero de test")

# Etiqueta de test no numérica: del test solo se lee la marca temporal, la
# valoración no se interpreta y no provoca error ni entra en las métricas.
DATA_TEST_NO_NUMERICA = (
    "userId,movieId,rating,timestamp\n"
    "1,1,4,1640995199\n"
    "2,2,2,1640995200\n"
    "3,3,3,1640995198\n"
    "9,9,NO_ES_UN_NUMERO,1672531200\n"
)
try:
    resultado = run_simple(DATA_TEST_NO_NUMERICA)
    comprobar(resultado["recuentos"] == {"train": 2, "validacion": 1, "test": 1},
              "etiqueta de test no numérica: recuento de test sin error")
    comprobar(resultado["predicciones_test"] == 0,
              "etiqueta de test no numérica: sin predicciones de test")
    comprobar(resultado["validacion"]["global"]["recuento"] == 1,
              "etiqueta de test no numérica: validación intacta")
except ValueError as exc:
    comprobar(False, "etiqueta de test no numérica no debía provocar error: {}".format(exc))

# Usuario con varias filas de entrenamiento y varias de validación.
# Entrenamiento: película 50 con 4,5,3 del usuario 20 y un 4 del usuario 21;
# película 60 con un 5 del usuario 21. Medias: película 50 (16, 4), película
# 60 (5, 1), global (21, 5), media global 4,2.
# Residuos LOO del usuario 20 (película 50, 4 filas):
#   r=4: prior 17/4, película (12+10*17/4)/13 = 54,5/13; residuo 4-54,5/13
#   r=5: prior 16/4, película (11+40)/13 = 51/13;  residuo 5-51/13
#   r=3: prior 18/4, película (13+45)/13 = 58/13;  residuo 3-58/13
#   suma = -7,5/13 en 3 filas -> ajuste = (-7,5/13)/(3+10) = -15/338
# Residuos LOO del usuario 21: r=4 en película 50 -> 4-54,5/13 = -2,5/13;
#   r=5 en película 60 -> prior 4, película 4,0; residuo 1.
#   ajuste = (-2,5/13 + 1)/12 = 7/104.
# Predicciones en validación (película 50: base (16+42)/14 = 29/7;
# película 60: base (5+42)/11 = 47/11; recortes no aplican):
#   usuario 20: base 29/7, modelo 29/7 - 15/338
#   usuario 21: base 47/11, modelo 47/11 + 7/104
DATA_VARIAS_FILAS = (
    "userId,movieId,rating,timestamp\n"
    "20,50,4,1640995100\n"
    "20,50,5,1640995150\n"
    "20,50,3,1640995160\n"
    "21,50,4,1640995170\n"
    "21,60,5,1640995180\n"
    "20,50,4,1640995201\n"  # validación
    "20,50,2,1640995202\n"  # validación
    "21,60,5,1640995203\n"  # validación
    "30,70,4,1672531201\n"  # test: no entra en las métricas
)
resultado = run_simple(DATA_VARIAS_FILAS)
grupos = resultado["validacion"]
ajuste = resultado["ajuste_usuario"]
comprobar(resultado["recuentos"] == {"train": 5, "validacion": 3, "test": 1},
          "usuario con varias filas: recuentos")
comprobar(ajuste["filas_loo"] == 5 and ajuste["filas_sin_estimacion_loo"] == 0,
          "usuario con varias filas: cinco filas con estimación LOO")
comprobar(ajuste["usuarios_vistos_entrenamiento"] == 2 and ajuste["perfiles_usuario"] == 2,
          "usuario con varias filas: dos usuarios vistos, dos perfiles")
con = grupos["usuario_con_historial"]
sin = grupos["usuario_sin_historial"]
comprobar(con["recuento"] == 3 and sin["recuento"] == 0,
          "usuario con varias filas: los tres de validación tienen historial")
comprobar(sin["modelo"]["rmse"] is None,
          "usuario con varias filas: grupo sin historial vacío y sin métrica inventada")
base_rmse = math.sqrt(((4 - 29 / 7) ** 2 + (2 - 29 / 7) ** 2 + (5 - 47 / 11) ** 2) / 3)
base_mae = (abs(4 - 29 / 7) + abs(2 - 29 / 7) + abs(5 - 47 / 11)) / 3
comprobar(abs(con["base_pelicula"]["rmse"] - base_rmse) < 1e-12,
          "usuario con varias filas: RMSE base de película exacto")
comprobar(abs(con["base_pelicula"]["mae"] - base_mae) < 1e-12,
          "usuario con varias filas: MAE base de película exacto")
errores_modelo = (4 - (29 / 7 - 15 / 338), 2 - (29 / 7 - 15 / 338), 5 - (47 / 11 + 7 / 104))
modelo_rmse = math.sqrt(sum(error * error for error in errores_modelo) / 3)
modelo_mae = sum(abs(error) for error in errores_modelo) / 3
comprobar(abs(con["modelo"]["rmse"] - modelo_rmse) < 1e-12,
          "usuario con varias filas: RMSE del modelo con el perfil agregado exacto")
comprobar(abs(con["modelo"]["mae"] - modelo_mae) < 1e-12,
          "usuario con varias filas: MAE del modelo con el perfil agregado exacto")
comprobar(con["modelo"]["rmse"] != con["base_pelicula"]["rmse"],
          "usuario con varias filas: el ajuste de usuario cambia la predicción")
comprobar(resultado["predicciones_test"] == 0,
          "usuario con varias filas: sin predicciones de test")
comprobar(resultado["entrenamiento_loo"]["recuento"] == 5,
          "usuario con varias filas: cinco diagnósticos LOO de entrenamiento")

# Entrenamiento de una sola fila: sin media global LOO (0/0), sin perfiles.
DATA_UNA_FILA = (
    "userId,movieId,rating,timestamp\n"
    "9,8,4,1640995199\n"
    "9,8,5,1640995200\n"
    "7,3,2,1640995201\n"
)
resultado_uno = run_simple(DATA_UNA_FILA)
grupos_uno = resultado_uno["validacion"]
ajuste_uno = resultado_uno["ajuste_usuario"]
comprobar(resultado_uno["recuentos"] == {"train": 1, "validacion": 2, "test": 0},
          "recuentos del entrenamiento de una fila")
comprobar(ajuste_uno["filas_loo"] == 0 and ajuste_uno["filas_sin_estimacion_loo"] == 1,
          "entrenamiento de una fila: contabilizada sin estimación LOO, sin datos inventados")
comprobar(ajuste_uno["usuarios_vistos_entrenamiento"] == 1 and ajuste_uno["perfiles_usuario"] == 0,
          "entrenamiento de una fila: usuario visto sin perfil")
comprobar(grupos_uno["usuario_con_historial"]["modelo"] == grupos_uno["usuario_con_historial"]["base_pelicula"],
          "usuario visto sin perfil: ajuste neutro, modelo igual a base")
comprobar(abs(grupos_uno["usuario_con_historial"]["modelo"]["rmse"] - 1.0) < 1e-12,
          "entrenamiento de una fila: RMSE 1.0 en con_historial")
loo_uno = resultado_uno["entrenamiento_loo"]
comprobar(loo_uno["recuento"] == 0 and loo_uno["media_global_loo"]["rmse"] is None,
          "entrenamiento de una fila: diagnóstico LOO vacío y sin métrica inventada")

# Entrenamiento vacío: error explícito, sin fabricar medias.
try:
    run_simple("userId,movieId,rating,timestamp\n1,1,4,1640995200\n")
    comprobar(False, "entrenamiento vacío debía fallar")
except ValueError:
    comprobar(True, "entrenamiento vacío: error explícito")

# Unidades de loo_estimates y utilidades.
prior, pelicula = modelo.loo_estimates(5.0, 1, 5.0, 6.0, 2)
comprobar(prior == 1.0 and pelicula == 1.0,
          "película con una sola observación decae en el prior global LOO")
prior, pelicula = modelo.loo_estimates(9.0, 2, 5.0, 6.0, 2)
comprobar(prior == 1.0 and abs(pelicula - 14 / 11) < 1e-12,
          "LOO excluye la propia fila de película y de global (14/11, no 39/12)")
comprobar(modelo.loo_estimates(4.0, 1, 4.0, 4.0, 1) is None,
          "entrenamiento de una fila: LOO indefinido devuelve None")
comprobar(modelo.estimate({}, 1, 3.0) == 3.0 and modelo.clip(0) == 0.5 and modelo.clip(6) == 5.0,
          "estimate sin datos y recorte de predicciones")
comprobar(modelo.finish(modelo.metrics())["modelo"] == {"rmse": None, "mae": None},
          "grupo vacío sin métrica inventada")

print("{} pruebas superadas.".format(SUPERADAS))
if FALLOS:
    sys.exit(1)
