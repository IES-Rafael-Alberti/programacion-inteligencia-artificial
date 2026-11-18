# Publicación de recursos de clase — PIA

Procedimiento web reutilizado de DWES, sin modificar sus scripts ni copiar el HAR.
`publicar_recursos.py` importa `session`, subida multipart y gestión de borradores
desde la automatización privada de DWES por ruta absoluta. Credenciales y cookies
solo en memoria; nunca guardar HTML de formularios con `sesskey`.

## Operación verificada el 18/11/2026

- Curso 930: Programación de Inteligencia Artificial.
- Tarea 492248, «Primer clasificador: Titanic», ya existente y visible.
- Su ZIP ya contenía notebook, Titanic, teoría y LEEME; solo el LEEME difería:
  se retiró su sección de distribución docente.
- Sustituido únicamente el ZIP en sus adjuntos, sin crear otra actividad.
- Descarga posterior idéntica por SHA-256; los controles del formulario antes y
  después coinciden mediante la proyección del procedimiento de DWES.
- No se consultan entregas individuales ni se realizan operaciones de calificación.
- Evidencias `evidencias-20261118T001842Z/`: ZIP anterior, ZIP publicado y
  `operacion.json`, sin claves ni cookies.
- FAQ 493228: descarga directa JSON del notebook; fuentes coinciden con el local.
- Carpeta «Entornos Python» 455701: manuales Pixi y Conda idénticos byte a byte.
- Documentación UD3 491559 incluye 05, 05a y 05b; no se modifica.

## Uso desde la raíz de PIA

```bash
python3 03-machine-learning/99-profesor/moodle-recursos/publicar_recursos.py
python3 03-machine-learning/99-profesor/moodle-recursos/publicar_recursos.py --inspeccionar-recursos
```

`--actualizar-zip` es una operación de escritura **específica de esta tarea**:
exige curso/nombre esperados, cuatro archivos y diferencias únicamente en el LEEME,
con comprobación de cambios concurrentes y de configuración al terminar. Si el ZIP
publicado ya es idéntico, no hace nada. No es un publicador genérico; no usar para
otras tareas o contenidos sin adaptar y revisar las guardas.

Si CAS devuelve un fallo HTTP antes de abrir el curso, no se ha iniciado la
actualización. Si falla después de guardar, revisar `operacion.json` y volver a
descargar antes de repetir. No imprimir excepciones con URLs o estados de sesión.
