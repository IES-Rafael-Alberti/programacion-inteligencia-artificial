# 03 · Laboratorios

Laboratorios evaluables de la UD4. Cada laboratorio incluye enunciado, rúbrica y plantilla de entrega.

## Antes de empezar

- Sigue los laboratorios en orden.
- TensorFlow Playground se abre en el navegador y no necesita entorno local.
- Para el Laboratorio 3, ejecuta desde la raíz `pixi run --environment ud4 jupyter lab`: el entorno trae Keras (TensorFlow) y PyTorch. Keras es la opción recomendada para la primera implementación; PyTorch, si se quiere el bucle de entrenamiento explícito.
- Las plantillas de `05-recursos/modelado-entornos/` son referencias contextuales, no alternativas por defecto.
- Todas las entregas se rigen por las [normas comunes de entrega y uso de IA](../../../docs/normas-entregas-y-uso-de-ia.md).

---

## Laboratorios

### [Laboratorio 1 — TF Playground](Laboratorio1/)

Exploración visual de redes neuronales con [TensorFlow Playground](https://playground.tensorflow.org/).

| Archivo | Descripción |
|---|---|
| `TensorFlowPlayGround.pdf` | Enunciado completo |
| `TensorFlowPlayGround_Entrega.md` | Plantilla de entrega |
| `TensorFlowPlayGround-Rubrica.md` | Rúbrica de evaluación |
| `tf-playground-datasets.ipynb` | Notebook con datasets de apoyo |
| `TensorFlowPlayGround.org/.tex` | Fuentes del enunciado |
| `TensorFlowPlayGround-V1.org` | Versión anterior (referencia) |

**Relacionado con:** [índice de fundamentos](../../01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Indice_Parte_I.md).

---

### [Laboratorio 2 — Backpropagation desde cero](Laboratorio2/)

Implementación manual del algoritmo de backpropagation en Python puro, sin frameworks.

| Archivo | Descripción |
|---|---|
| `EstudioImplementacionBackpropagation.pdf` | Enunciado completo |
| `EstudioImplementacionBackpropagation-Entrega.md` | Plantilla de entrega |
| `EstudioImplementacionBackpropagation-Rubrica.md` | Rúbrica de evaluación |
| `backpropagationRNAscratch.py` | Versión funcional de referencia (RNA desde cero, Python estándar) |
| `backPropScratch.py` | Versión orientada a objetos en NumPy sobre el mismo dataset; su escalado se ajusta solo con entrenamiento (punto de análisis frente a la funcional) |
| `wheat-seeds.csv`, `xor.csv` | Datos necesarios por los scripts; en local están en la carpeta y fuera de Git se distribuyen por Moodle |

> La versión OO original que había en esta carpeta estaba rota (constructor que fallaba, llamadas con firma equivocada); se conserva en `90-archivo/laboratorios/Laboratorio2/` como referencia.

**Relacionado con:** [`UD4_Bloque_08_Backpropagation.md`](../../01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Bloque_08_Backpropagation.md) y scripts en [`fundamentos-scripts/`](../../02-ejemplos/fundamentos-scripts/).

---

### [Laboratorio 3 — De Playground a código real](Laboratorio3/)

Transición de la experimentación visual en TF Playground a implementación real con un framework.

| Archivo | Descripción |
|---|---|
| `DePlayground_a_CodigoReal.pdf` | Enunciado completo |
| `DePlayground_a_CodigoReal-Entrega.md` | Plantilla de entrega |
| `DePlayground_a_CodigoReal-Rubrica.md` | Rúbrica de evaluación |

**Relacionado con:** [`frameworks/`](../../02-ejemplos/frameworks/) — implementación con Keras/PyTorch.

---

## Progresión

Los laboratorios siguen el orden del módulo:

```
Lab 1 (exploración visual)  →  Lab 2 (matemática manual)  →  Lab 3 (código real)
```
