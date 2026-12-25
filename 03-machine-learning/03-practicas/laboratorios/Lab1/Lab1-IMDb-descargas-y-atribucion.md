# Lab1 Películas — Descargas de IMDb y atribución

Este complemento es **opcional**. No sustituye el ZIP del laboratorio ni cambia la entrega. Si ya has empezado con TMDB y OMDb, puedes continuar como hasta ahora.

## Descarga oficial gratuita, sin cuenta ni clave

IMDb publica [archivos TSV comprimidos](https://datasets.imdbws.com/) que se actualizan a diario. Descarga solo lo que necesites:

| Archivo | Qué aporta |
|---|---|
| [`title.ratings.tsv.gz`](https://datasets.imdbws.com/title.ratings.tsv.gz) | `tconst` (identificador IMDb), `averageRating` (nota media) y `numVotes` (número de votos). Empieza por este si solo quieres enriquecer tu tabla con valoraciones. |
| [`title.basics.tsv.gz`](https://datasets.imdbws.com/title.basics.tsv.gz) | Título, año, duración y géneros. Es más grande y solo hace falta si necesitas esos campos. |

Para cruzar las valoraciones, relaciona el identificador IMDb de la película en TMDB (`imdb_id`, por ejemplo `tt0133093`) con `tconst` en el TSV. Así puedes distinguir obras que comparten título. Una película sin coincidencia se queda sin valoración: eso no equivale a una nota de cero. El [esquema oficial](https://developer.imdb.com/non-commercial-datasets/) explica las columnas y el marcador `\N` para valores ausentes.

## Atribución y límites de uso

Las [condiciones de IMDb](https://help.imdb.com/article/imdb/general-information/can-i-use-imdb-data-in-my-software/G5JTRESSHJBBHTGX) limitan estos datos al **uso personal y no comercial**. Descárgalos desde el sitio oficial y conserva la copia en local. No subas a Moodle ni a un repositorio los TSV ni una base derivada que redistribuya esos datos. No extraigas datos automáticamente de las páginas de IMDb.

Si usas estos datos en tu análisis local, incluye en el cuaderno o la memoria la atribución que exige IMDb, en el original:

> Information courtesy of IMDb (https://www.imdb.com). Used with permission.

La atribución no sustituye el permiso de redistribución. Si quieres mostrar cómo hiciste el cruce, comparte el código, el enlace oficial y los recuentos de comprobación, no una copia de la base.

## API de IMDb: no recomendamos activar la prueba

La [API oficial de IMDb](https://data.imdb.com/documentation/api-documentation/getting-access/) se ofrece por suscripción a través de AWS Data Exchange. Se puede solicitar una prueba, pero **no hace falta activarla para este laboratorio**. Es fácil recordar cuándo empieza una prueba y pasar por alto cuándo termina o qué cargos prevén las condiciones. No abras una suscripción para hacer la práctica: usa la descarga oficial si necesitas datos de IMDb.

**OMDb es otro servicio**, no la API oficial de IMDb. Es el que usa el ZIP del laboratorio y [ofrece una clave gratuita](https://www.omdbapi.com/apikey.aspx) con un límite anunciado de 1.000 consultas diarias.
