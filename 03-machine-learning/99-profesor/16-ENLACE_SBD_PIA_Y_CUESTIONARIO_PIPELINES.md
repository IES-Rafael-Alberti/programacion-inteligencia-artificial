# PIA UD3 — Cuaderno 15, cuestionario y enlace con SBD

> **Criterio vigente para el 2/12:** prevalece el [enunciado de Titanic fase 2](../03-practicas/titanic-desde-almacenamiento/README.md), publicado en Moodle (511270). La tarea se califica sobre 10 con su propia rúbrica; se entregan `entrega.md` y `cuaderno-15.ipynb` ejecutado. SBD tiene su propia entrega (511271). La copia de respaldo verificada no penaliza. El cuestionario 05 es independiente, aún no publicado. El esquema 9+1 de abajo es histórico y no se aplica a la tarea publicada.

## Preparación

- **En SBD:** con AWS Academy, crear un bucket privado, subir el `titanic.csv` original y comprobar que se recupera. RustFS es el candidato local, no un requisito ni un servicio desplegado en el aula. Usar solo datos docentes públicos autorizados; no incluir contraseñas, tokens ni enlaces de acceso en el informe. El informe de SBD deja constancia del procedimiento y la comprobación de recuperación. Su evaluación es independiente de PIA.
- **Archivo único:** `03-machine-learning/03-practicas/titanic.csv`. SHA-256 `8331e5a2532f5fdb66153a8fc053df08a7dc9d2584f246c7fb1752f0a7139ca5`. No exportarlo de nuevo con otra herramienta ni renombrar columnas.
- **En PIA:** `03-machine-learning/02-ejemplos/15-preprocesado-pipelines-titanic.ipynb`, entorno `ud2`. El CSV descargado se coloca junto al cuaderno; en una copia completa del repositorio también se localiza el CSV original. No instalar componentes de almacenamiento para ejecutar el cuaderno.

## Propuesta inicial 9+1 — no aplicable a la tarea publicada

**Hasta 9 puntos por el cuaderno–cuestionario y 1 por demostrar el enlace SBD → PIA. Máximo total: 10.** La parte de pipelines es idéntica con cualquier vía de entrada. No se pierde el punto por una caída o caducidad de la plataforma si el enlace se puede acreditar por la vía de contingencia.

| Parte | Puntos | Evidencia |
|---|---:|---|
| Preprocesado y pipelines | 9 | Nueve preguntas de 1 punto en `03-machine-learning/04-evaluacion/05-preprocesado-pipelines-titanic.gift`: leer resultados, explicar dónde se aprende y reejecutar la comparación `median` → `mean`. |
| Enlace SBD → PIA | 1 | Mostrar al profesor, de forma individual, el fichero recuperado del bucket privado y el SHA-256 coincidente que produce la celda de carga de PIA. |
| Vía de contingencia del mismo punto | hasta 1 | Si caduca el laboratorio o falla el servicio, mostrar la evidencia del informe de SBD y verificar que el CSV local coincide con el original, explicando cómo se reutilizó en PIA. No suma un segundo punto. |

El GIFT no incorpora el punto de evidencia manual. En Moodle, si se configura, el cuestionario debe aportar **hasta 9** al total del par y el punto restante debe registrarse por separado o mediante una única nota final sobre 10. No crear automáticamente actividades ni alterar el calificador sin decidir el mecanismo. No duplicar notas de SBD en PIA.

## Clave de comprobación docente

- Split: 712/179; mediana de `Age` en entrenamiento: 28,5; categoría desconocida: ambas columnas de `Sex` a cero.
- Reserva del modelo base: exactitud 0,777; matriz en orden `[0, 1]`: `[[93, 17], [23, 46]]`.
- §7, sin editar: B reproduce A. Tras cambiar `estrategia_B` a `"mean"`: edad imputada 29,8077 y edad escalada 0,0000 en la fila fija. La clase predicha se mantiene en 1; probabilidad aproximada de 0,6812 a 0,6780. No volver a usar la exactitud de la reserva para elegir.
