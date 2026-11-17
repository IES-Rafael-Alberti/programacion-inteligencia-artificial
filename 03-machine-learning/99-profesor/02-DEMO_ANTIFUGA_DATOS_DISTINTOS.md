# Microdemo docente: aprender una mediana sin mirar prueba

Usar después de separar X/y y antes de ejecutar el pipeline de Titanic. Duración:
5–10 minutos. Los datos inventados no pertenecen a Titanic ni a la práctica.

**Situación:** una aplicación registra tiempos de respuesta en milisegundos.
Falta un valor en cada grupo; queremos reemplazarlo por una mediana.

## Qué queremos demostrar, y qué no

Antes de mostrar código, contar esta historia:

> «Vamos a preparar datos para un modelo. Algunas peticiones no tienen registrada
> su duración. Decidimos sustituir los huecos por un valor típico. Pero tenemos
> unas peticiones para aprender y otras guardadas para comprobar cómo funcionaría
> con datos nuevos. ¿De cuáles podemos aprender ese valor típico?».

No estamos entrenando todavía un clasificador con estos seis tiempos. Aislamos
**una sola operación que aprende de los datos**, la imputación, para ver la fuga.
La separación de este ejemplo está fijada de antemano, no elegida para mejorar
una métrica.

Escribir primero, sin ejecutar:

| Uso | Duraciones observadas | Hueco |
|---|---|---|
| Aprender (train) | 100, 200, 300 | una duración sin registrar |
| Comprobar (test) | 10000 | otra duración sin registrar |

Los huecos son `NaN`, no ceros. La mediana de 100, 200 y 300 es **200**.
Esta es nuestra regla aprendida. Una petición nueva de 10000 ms puede ser real:
no es un error que debamos corregir automáticamente ni justifica volver a aprender
el imputador con test.

## Paso 1. Ejecutar la preparación correcta

```python
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer

train = pd.DataFrame({"duracion_ms": [100., 200., 300., np.nan]})
test = pd.DataFrame({"duracion_ms": [10000., np.nan]})
imputador = SimpleImputer(strategy="median")
train_preparado = imputador.fit_transform(train)
test_preparado = imputador.transform(test)
print("Mediana aprendida de train:", imputador.statistics_[0])
print("Train preparado:", train_preparado.ravel())
print("Test transformado:", test_preparado.ravel())
assert imputador.statistics_[0] == 200
assert test_preparado[1, 0] == 200
```

**Lo que debe verse:** train termina en `[100, 200, 300, 200]`; test queda
`[10000, 200]`. El dato de 10000 permanece intacto y el hueco se rellena con
200, porque esa es la regla aprendida antes de recibir prueba.

## Paso 2. Mostrar el error deliberado

Preguntar: «¿Y si junto todo antes de aprender?». Ejecutar este bloque después:

```python
# MAL A PROPÓSITO: prueba participa en aprender una regla de preparación.
todo = pd.concat([train, test], ignore_index=True)
imputador_con_fuga = SimpleImputer(strategy="median").fit(todo)
print("Mediana si dejamos entrar test:", imputador_con_fuga.statistics_[0])
assert imputador_con_fuga.statistics_[0] == 250
```

Ahora los valores observados son 100, 200, 300 y 10000: los centrales son
200 y 300, por lo que su mediana es **250**. Los mismos huecos se rellenarían
de otra forma solo por haber mirado el conjunto reservado.

**Conclusión para decir en voz alta:** «El error no consiste en usar test como
entrada de una predicción. Eso hay que hacerlo. Consiste en usarlo para aprender
la regla con la que preparamos los datos. Por eso ajustamos con train y aplicamos
esa misma regla a test».

Este ejemplo no muestra una mejora artificial de exactitud ni demuestra cuánto
cambiará una métrica; muestra que test influyó en el ajuste. No afirmar que
250 sea siempre peor que 200: el problema es el procedimiento de evaluación.

## Paso 3. Conectar con la práctica, sin saltar a otro cuaderno

Abrir `03-machine-learning/03-practicas/01-primer-clasificador-titanic.ipynb`,
sección **3. Preparación y modelo juntos**. Señalar `modelo.fit(X_train, y_train)`
y luego `modelo.predict(X_test)`. El pipeline guarda las reglas de imputación,
escalado y codificación aprendidas en train. No hace falta repetir el apartado
de ML de `02-tratamiento-datos/03-practicas/04_sesion_titanic.ipynb`.

1. Antes de ejecutar: «¿Qué número reemplazará los huecos?».
2. Ejecutar y comprobar: 200 se aprende **solo de train** y se aplica a ambos.
3. Preguntar: «¿Qué pasa si calculo la mediana con todos, incluidos los de test?».
   En este ejemplo cambiaría a 250; el dato reservado habría influido en el ajuste.
4. Relacionar con el pipeline del alumnado: imputación, codificación, escalado y
   clasificador aprenden durante `modelo.fit(X_train, y_train)`; `predict(X_test)`
   aplica lo aprendido.

El ejemplo muestra la mecánica; no presenta una evaluación ni demuestra que la
mediana sea siempre la mejor estrategia. No hace falta mostrar toda la sintaxis
del pipeline antes de que el alumnado empiece a probarlo.
