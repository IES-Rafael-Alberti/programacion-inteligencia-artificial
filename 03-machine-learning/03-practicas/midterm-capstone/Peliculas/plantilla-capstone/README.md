# Proyecto integrador: análisis de valoraciones de películas

> **Borrador de plantilla no publicado.** Este README orienta sobre el proyecto y su ejecución; no es el enunciado ni una actividad abierta. Existe un [borrador del enunciado con el nombre de la tarea](ProyectoIntegrador_AnalisisValoracionesPeliculas.md). El profesorado debe revisar y aprobar las condiciones antes de distribuirlo. En su repositorio, el equipo debe mantener este README con un enlace al enunciado y al índice `docs/analisis.md` de su análisis, además de las instrucciones técnicas; ese índice lo crea el equipo durante el trabajo, por lo que esta plantilla todavía no incluye el enlace.

El proyecto consiste en estimar la valoración individual que una persona daría a una película, en la escala de 0,5 a 5 estrellas, utilizando MovieLens 32M completo. Es un problema de predicción de valoraciones observadas, no de ordenación de películas ni de evaluación de un recomendador completo.

## Primeros pasos

1. Consulta el [recorrido de ocho etapas](docs/recorrido.md) y el [protocolo de datos y evaluación](docs/protocolo.md).
2. Obtén MovieLens 32M desde la [fuente oficial de GroupLens](https://grouplens.org/datasets/movielens/32m/) y revisa las condiciones de uso y licencia incluidas con el conjunto. Conserva los archivos originales localmente; no incorpores el ZIP, los CSV ni las salidas generadas a la plantilla.
3. Comprueba los cortes temporales antes de explorar los datos. El análisis exploratorio utiliza exclusivamente entrenamiento.
4. Construye tus propias referencias y tu modelo, compara en validación y reserva el test para la evaluación final única.

## Preparación técnica

La preparación y las pruebas utilizan Python y su biblioteca estándar. Las bibliotecas adicionales necesarias para el análisis y el modelado se decidirán y documentarán al completar el proyecto. Reserva espacio suficiente tanto para el ZIP como para los CSV generados: se trabaja con el conjunto completo.

Desde la raíz de la plantilla, crea primero el directorio `data` si no existe. Descarga el ZIP original fuera del repositorio y sustituye la ruta de ejemplo por su ubicación. El directorio de salida `data/preparado` **no debe existir**: el programa no sobrescribe un destino existente. Mantén también los CSV generados fuera del control de versiones; no incluyas datos ni salidas en el repositorio. Usa comillas para las rutas, especialmente si contienen espacios.

En Linux:

```bash
python3 src/movielens_split.py prepare "ruta/ml-32m.zip" "data/preparado"
python3 src/movielens_split.py paths "data/preparado"
python3 -m unittest discover -s tests -v
```

En Windows, desde la raíz de la plantilla:

```text
py -3 src/movielens_split.py prepare "ruta/ml-32m.zip" "data/preparado"
py -3 src/movielens_split.py paths "data/preparado"
py -3 -m unittest discover -s tests -v
```

La preparación lee las valoraciones del ZIP y las separa por fecha en CSV de entrenamiento, validación y test, sin cargarlas completas en memoria. Al terminar crea el **directorio marcador** `.complete`. El comando `paths` comprueba ese marcador y la existencia de `train.csv` y `val.csv` antes de mostrar sus rutas; no accede a test. Puede haber particiones sin valoraciones, sin aviso ni recuento: comprueba los recuentos como parte de tu trabajo. En cambio, se rechaza un `ratings.csv` sin ninguna fila de datos.

Si la preparación falla después de crear el directorio de salida, conserva el directorio parcial para inspeccionarlo y borrarlo manualmente cuando proceda; no se elimina automáticamente. Revisa el mensaje de error y, si vas a repetirla, utiliza otro destino inexistente o elimina manualmente el directorio parcial tras comprobar su contenido. Tampoco se sobrescribe una salida completa existente. La reserva del directorio y estas garantías presuponen procesos cooperativos, no protegen frente a modificaciones externas.

Solo después de fijar el modelo, para acceder explícitamente a test con aviso:

```text
python3 src/movielens_split.py paths "data/preparado" --final
```

En Windows sustituye `python3` por `py -3`. Este comando emite un aviso, comprueba el directorio marcador y la existencia de `test.csv`, abre el CSV de test y muestra su ruta, pero no calcula métricas. La separación y `paths` no bloquean el acceso al CSV original ni protegen físicamente test: su reserva es metodológica y depende del proceso descrito en el [protocolo](docs/protocolo.md).

El programa únicamente prepara las particiones y facilita sus rutas; no incluye cuadernos ni funciones de carga de datos en memoria. El alumnado desarrollará el análisis, las referencias y el modelo.

## Condiciones pendientes

La autorización de publicación del enunciado y de esta plantilla sigue pendiente de decisión docente, junto con las fechas, la visibilidad y el resto de condiciones de evaluación. La modalidad acordada (22/12) es la entrega individual en Moodle del enlace al repositorio compartido de cada equipo, junto al identificador del último commit entregado; quedan pendientes el plazo y otros detalles de evaluación, entre ellos el uso indebido del test de clasificación, las ponderaciones de CE y el tratamiento de otros incumplimientos.

El reparto confirmado es: regresión obligatoria hasta 8 puntos, [clasificación opcional](docs/ampliacion-clasificacion.md) hasta 1 punto y [clustering opcional](docs/ampliacion-clustering.md) hasta 1 punto. Sin realizar ninguna ampliación, la puntuación máxima es 8. Los descriptores de los cinco criterios de la rúbrica quedaron aprobados (22/12); el profesor también aprobó sumar sus puntuaciones con decimales y el orden de aplicación de la deducción por uso indebido del test de regresión. Los detalles figuran en el [borrador del enunciado](ProyectoIntegrador_AnalisisValoracionesPeliculas.md). Sigue pendiente completar otras condiciones de evaluación y autorizar la publicación, por lo que la rúbrica sigue siendo un borrador no publicado. Los criterios de trabajo del recorrido no fijan por sí mismos la evaluación.
