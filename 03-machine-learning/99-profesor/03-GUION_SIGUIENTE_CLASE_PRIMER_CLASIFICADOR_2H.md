# Siguiente clase — FAQ breve, repaso de entornos y primer clasificador (2 h)

> Plan anterior de 120 min, conservado como referencia. Para la próxima sesión, consultar `HORIZONTE.md` y los guiones breves de UD3.
> Orden acordado: cierre breve del FAQ → Pixi → Conda → primer clasificador.
> No hay que terminar todo el FAQ en el aula: lo restante queda como trabajo autónomo.

## 0. Dónde nos quedamos: confirmado por el profesor

- Terminada la actividad de motores y realizadas sus presentaciones.
- Trabajados CRISP-DM y preparación para ML.
- Presentada la práctica del primer clasificador, **todavía sin ejecutar por el alumnado**.
- FAQ de pandas trabajado casi hasta el final, sin último apartado preciso.
- No se llegó al repaso de Pixi/Conda. Es recordatorio del taller anterior,
  no instalación desde cero ni creación de dos entornos nuevos para todo el grupo.
- Las presentaciones recibidas por correo se añadirán a la carpeta de descarga
  cuando se descarguen las entregas. No darlas aún por archivadas ni corregidas.

Este guion sustituye como planificación activa al guion del lunes de 3 h.
No se vuelve a empezar con motores ni se repiten las exposiciones.

### Objetivo observable

Identificar el Python/kernel que está ejecutando cada pareja, abrir la práctica
y comprender X/y, separación y preparación antes de interpretar predicciones.
Si falta tiempo, el mínimo es llegar al pipeline y explicar qué aprende de train;
matriz y cierre se retoman después. No entran nuevos algoritmos, GridSearch ni GPU.

## 1. Qué abrir, dónde está y para qué

Todas las rutas parten de la raíz **PIA/**. Se muestran como texto para poder
copiarlas o encontrarlas en el explorador, sin depender de enlaces de MarkText.

| Orden | Archivo y carpeta | Quién lo usa / finalidad |
|---|---|---|
| 1 | `02-tratamiento-datos/03-practicas/ejercicios_seleccionados/00-FAQ-Repaso-pandas.ipynb` | Grupo: localizar una duda final, sin repetir sus 35 consultas |
| 2 | `02-tratamiento-datos/01-teoria/00b-manual-pixi-pia.md` | Profesor: «Conceptos esenciales», «Seleccionar un entorno» y «VS Code y Jupyter» |
| 3 | `02-tratamiento-datos/01-teoria/00c-manual-conda-pia.md` | Profesor: «Jupyter y VS Code» y «Chuleta de cierre»; no instalación |
| 4 | `03-machine-learning/03-practicas/01-primer-clasificador-titanic.ipynb` | Alumnado: único cuaderno principal del tramo ML |
| 5 | `03-machine-learning/99-profesor/02-DEMO_ANTIFUGA_DATOS_DISTINTOS.md` | Profesor: breve demostración antes del pipeline; no otra tarea |
| 6 | `03-machine-learning/01-teoria/05b-primeros-clasificadores.md` | Consulta: Dummy y logística; no lectura completa previa |
| Apoyo | `03-machine-learning/99-profesor/01-primer-clasificador-titanic-ejecutado.ipynb` | Copia docente si hay problemas de ejecución |

Para distribuir: `03-machine-learning/03-practicas/01-primer-clasificador-titanic-moodle.zip`.
Extraído, cuaderno y CSV deben quedar juntos. El ZIP incluye LEEME y teoría.

### Qué NO abrir como actividad adicional

- `02-tratamiento-datos/03-practicas/04_sesion_titanic.ipynb`: es de **UD2**.
  Su apartado 4 es la preparación para ML ya recogida en el 01 de UD3.
  No se hace 01 y después 04 para repetir separación, imputación y codificación.
  Sus apartados gráficos/EDA se conservan como material de UD2; no se arrastran
  a esta primera práctica de clasificación.
- `03-machine-learning/02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb`:
  es un repaso con varios problemas. Guardarlo para después; no es continuación
  obligatoria al terminar 01.
- `03-machine-learning/02-ejemplos/04-cuml-vs-sklearn-demo.ipynb` es **otro 04**,
  de comparación GPU/CPU. Tampoco entra hoy.

Así evitamos confundir números repetidos entre unidades: **01 de prácticas UD3**
es el recorrido; **04 de prácticas UD2** es su antecedente, no el siguiente paso.

## 2. Preparación rápida del profesor

- [x] ZIP de ML disponible y actualizado en Moodle (tarea «Primer clasificador: Titanic»); descarga del 18/11 idéntica al local.
- [ ] Comprobar que cada pareja lo descarga y extrae en su equipo.
- [ ] Abrir el 01 y localizar sus secciones 1–5; no buscar recursos sobre la marcha.
- [ ] Tener a mano la demo antifuga y una celda vacía donde ejecutar sus dos bloques.
- [ ] Localizar en los manuales cómo ejecutar con el entorno **ya existente**.
  No exigir el repositorio completo al alumnado ni crear un proyecto Pixi nuevo
  durante el repaso. Tener un entorno Conda existente para la demostración docente;
  si no lo hay, mostrar el flujo y practicar con el entorno que sí funciona.
- [ ] Comprobar el kernel y la primera celda. En este equipo el kernel `ud2`
  funcionó; el registro `ud3` tiene una ruta antigua. No hacer instalaciones
  improvisadas en los equipos que ya funcionan.

## 3. Clase en orden: qué hacen, qué explicas y cuándo parar

| Minutos | Tipo | Abrir / sección | Acción y comprobación |
|---|---|---|---|
| 0–7 | PUESTA EN COMÚN | **FAQ**, punto señalado por el grupo | Una duda concreta; resto autónomo anotado |
| 7–12 | DEMOSTRACIÓN | **Manual Pixi**, selección de entorno/Jupyter | Mostrar Python y kernel del entorno existente |
| 12–19 | PRÁCTICA GUIADA | Terminal/VS Code, sin otro notebook | Quien usa Pixi identifica su intérprete; resto compara con su entorno |
| 19–23 | DEMOSTRACIÓN | **Manual Conda**, Jupyter/chuleta | Mostrar selección del entorno existente y diferencia terminal/kernel |
| 23–30 | PRÁCTICA GUIADA | Entorno que usa cada pareja | Comprobar Python e imports; no crear dos entornos por estudiante |
| 30–50 | PRÁCTICA GUIADA | **01**, secciones 1–2 | CSV, X/y y split; checkpoints 1–2 |
| 50–60 | DEMOSTRACIÓN | **Demo antifuga**, dos bloques | Historia, predicción, 200 frente a 250 y conclusión |
| 60–70 | DESCANSO | Guardar el 01 | Volver al mismo cuaderno |
| 70–85 | PRÁCTICA GUIADA | **01**, sección 3 | Pipeline, inspección de preparación y checkpoint 3 |
| 85–93 | EXPLICACIÓN | **Teoría 05b**, apartados 1–2 | Base frente a logística: qué aprende cada uno |
| 93–110 | PRÁCTICA GUIADA | **01**, sección 4 | Base, predicciones y matriz; checkpoint 4 |
| 110–117 | TRABAJO AUTÓNOMO | **01**, sección 5 | Acierto/error, propuesta de característica y limitación |
| 117–120 | CIERRE | Mismo cuaderno | Guardar, hecho/pendiente y próxima continuación |

### 0–7 — PUESTA EN COMÚN: cerrar el FAQ sin volver a impartirlo

Abrir `02-tratamiento-datos/03-practicas/ejercicios_seleccionados/00-FAQ-Repaso-pandas.ipynb`.
Preguntar «¿qué consulta de la parte final os impide continuar?». Atender una duda
concreta; si no aparece ninguna, confirmar la continuación autónoma y pasar antes
a entornos. No asumir un último apartado ni obligar a ejecutar todo lo restante
en estos siete minutos. El alumnado anota qué le falta; no se crea otra entrega.

### 7–19 — DEMOSTRACIÓN y PRÁCTICA GUIADA: Pixi

Referencia docente: `02-tratamiento-datos/01-teoria/00b-manual-pixi-pia.md`,
«Seleccionar un entorno» y «VS Code y Jupyter».

**Situación:** el paquete puede estar instalado, pero el notebook usar otro Python.
**Pregunta previa:** «¿Tener el paquete instalado en un entorno garantiza que
este kernel pueda importarlo?». Mostrar el entorno existente de Pixi y comprobar
el ejecutable en terminal y notebook; no lanzar instalación ni recrear el proyecto.

De 12 a 19, las parejas que usan Pixi repiten la comprobación; las demás identifican
su propio intérprete y comparan el mecanismo. En una celda de comprobación:

```python
import sys
print(sys.executable)
```

**Resultado esperado:** localizar qué Python ejecuta realmente y reconocer si es
el previsto. **Conclusión:** el gestor prepara el entorno; el kernel debe usarlo.
Si no coinciden, seleccionar el intérprete/kernel correcto antes de instalar nada.

### 19–30 — DEMOSTRACIÓN y PRÁCTICA GUIADA: Conda y comprobación común

Referencia docente: `02-tratamiento-datos/01-teoria/00c-manual-conda-pia.md`,
«Jupyter y VS Code» y «Chuleta de cierre».

Mostrar el mismo problema con un entorno Conda existente. Preguntar si activar
un entorno en terminal cambia automáticamente un kernel ya abierto: **no**.
Comparar el Python seleccionado y comprobar imports; no pedir a todo el grupo
que monte Conda además de Pixi. Desde el minuto 23, cada pareja trabaja con
**su entorno habitual que funciona**, señala su ejecutable y ejecuta:

```python
import pandas as pd
import sklearn
print(pd.__version__, sklearn.__version__)
```

Si falla, comprobar primero kernel e intérprete. Acotar la incidencia a cinco
minutos: continuar con una pareja o el respaldo docente y registrar ejecución
pendiente en ese equipo. No convertir el recordatorio en el taller completo.
**Transición:** cerrar los manuales y abrir el ZIP extraído de la práctica 01.

### 30–50 — PRÁCTICA GUIADA: arrancar el primer clasificador

«Ya habíamos presentado el recorrido. Hoy lo ejecutamos: queremos saber qué
aprende el modelo y cómo lo comprobamos, no conseguir el mejor porcentaje».

Archivo: `03-machine-learning/03-practicas/01-primer-clasificador-titanic.ipynb`,
secciones 1–2. Parejas alternan quién ejecuta y quién explica.

Antes de avanzar: cada pareja debe poder señalar **la respuesta y**, **las
características X**, y explicar para qué reservamos test.

### 50–60 — DEMOSTRACIÓN: antifuga, con una pregunta concreta

Archivo: `03-machine-learning/99-profesor/02-DEMO_ANTIFUGA_DATOS_DISTINTOS.md`.

No se trata de clasificar tiempos de respuesta. Solo de ver cómo un valor de
test cambia una regla de preparación si aprendemos con todo el archivo.
Primero train enseña la mediana **200**; al mezclar test sale **250**.
La pregunta final es «¿puede prueba influir en aprender esa regla?».
Volver inmediatamente a la sección 3 del 01 para identificar el mismo mecanismo.

### 70–85 — PRÁCTICA GUIADA: preparación dentro del 01, no volver al 04

Ejecutar el pipeline y observar el resultado de sus transformaciones.
No ajustar un segundo preprocesador ni volver a calcular estadísticas con test.
Cada pareja explica quién aprende medianas/categorías y qué hace `predict`.

### 85–93 — EXPLICACIÓN: primeros clasificadores

Abrir solo como apoyo `03-machine-learning/01-teoria/05b-primeros-clasificadores.md`,
apartados **1. Referencia** y **2. Regresión logística**.

Explicar «la base siempre predice la clase más frecuente de train; logística
combina las características para estimar probabilidades y clasificar».
No exigir cálculo de sigmoides ni detallar optimizadores.
Preguntar qué hace la base aunque cambien edad y tarifa de un pasajero.

### 93–110 — PRÁCTICA GUIADA: predicciones y errores

Volver a `03-machine-learning/03-practicas/01-primer-clasificador-titanic.ipynb`,
sección 4, para comparar y leer la matriz: filas reales, columnas predichas.
Cada pareja identifica un error y explica qué significa; no vuelve a entrenar
mirando el resultado de test.

### 110–117 — TRABAJO AUTÓNOMO: la actividad de cierre ES parte del 01

Resolver su sección 5: un acierto/tipo de error, una propuesta de característica
justificada y una limitación. Anotar aportación y hecho/pendiente. No abrir otra
tarea ni cambiar parámetros mirando test. El profesor concreta el canal de
recogida si quiere revisar los cuadernos; no se crea otra entrega automáticamente.

### 117–120 — CIERRE: guardar y dejar claro el siguiente paso

Cada pareja guarda y anota hasta qué sección ejecutó, qué duda queda y quién
participó. Recordar que el final del FAQ sigue como trabajo autónomo; no consta
terminado por todos. El profesor registra el avance antes de planificar más modelos.

## 4. Si van más lentos

Priorizar X/y, separación y preparación; no correr por llegar a la última celda.
Si el FAQ consume menos de siete minutos, dedicar el sobrante al 01. Si aparecen
muchas dudas, recogerlas y mantener un límite: no restar toda la práctica de ML.
El repaso de entornos termina en el minuto 30; las incidencias individuales se
anotan para clínica posterior. No aplazar automáticamente ML por repetir el taller.
Si la demo ocupa más, dejar la matriz/cierre para el principio de la siguiente
clase. Registrar dónde se quedó cada pareja; no dar por ejecutado lo solo mostrado.

## 5. Después, no necesariamente en esta sesión

Usar el cuaderno de modelos básicos para introducir otra técnica **por fragmentos**,
cuando el grupo pueda explicar el primer flujo. Regresión y GridSearch van después.
No hay obligación de terminar todo el material enlazado en una misma clase.
