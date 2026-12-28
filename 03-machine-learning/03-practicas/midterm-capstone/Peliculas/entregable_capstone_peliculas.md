# Entregable — Capstone de películas (MovieLens 32M)

> **Versión vigente:** este documento sustituye la versión anterior sobre IMDb/TMDB, clasificación con PyCaret y defensa. El proyecto actual es el capstone de predicción de valoraciones de MovieLens 32M; no se entrega aquella actividad ni se exige defensa.

La fuente de verdad para el alcance, los criterios, las fechas y las condiciones es el [enunciado vigente](plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md). Este documento resume qué se entrega y cómo se organiza.

## Qué se entrega

- **Repositorio del equipo**, creado desde la plantilla [`IES-Rafael-Alberti/plantilla-capstone-peliculas`](https://github.com/IES-Rafael-Alberti/plantilla-capstone) mediante «Use this template». Debe contener las evidencias documentales y el trabajo ejecutable descritos en el enunciado.
- **Entrega individual en Moodle de cada integrante**: enlace al repositorio compartido del equipo e identificador del último commit que entrega. La entrega de otra persona del equipo no sustituye la propia.
- En el repositorio, **un documento individual por integrante** con su aportación, conclusiones, aprendizaje, dificultades, reflexión y uso o no uso de IA, según el enunciado.

El plazo y el tratamiento de retrasos o de una entrega individual ausente son los indicados en el enunciado: cierre el **miércoles 27 de enero de 2027 a las 23:59**. No se entrega un ZIP ni una copia adicional del documento individual en Moodle.

## Organización de la plantilla y del trabajo

- `README.md`: guía desde la creación del repositorio del equipo hasta la preparación de datos, ejecución y comprobación del trabajo.
- `docs/`: documentos requeridos de análisis (`analisis.md`, `preparacion.md`, `modelado.md`, `evaluacion.md`), trazabilidad común de IA y, si se hacen ampliaciones, sus evidencias. La plantilla incluye scaffolds sin resultados ni soluciones.
- `notebooks/`: cuadernos del equipo para exploración, experimentos y análisis ejecutable. La plantilla no proporciona notebooks con soluciones.
- `src/`: utilidad de partición incluida y, opcionalmente, código reutilizable que el equipo decida extraer. No se exige desarrollar código de modelo en `src/`; se puede trabajar con cuadernos claros y ejecutables.

No se versionan MovieLens, archivos CSV ni salidas generadas. Consulta el [README de la plantilla](plantilla-capstone/README.md) para seguir los pasos técnicos. La regresión es obligatoria; clasificación y agrupamiento son ampliaciones opcionales. No se exige despliegue. El detalle completo y literal de los requisitos está en el enunciado enlazado arriba.
