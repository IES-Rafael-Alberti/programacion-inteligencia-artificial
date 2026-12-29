# UD4 · Teoría de Deep Learning base

Esta carpeta contiene la teoría que permanece en UD4 tras separar visión, NLP y series temporales hacia sus unidades naturales.

## Frontera de UD4

UD4 cubre:

- fundamentos de redes neuronales;
- tensores, activaciones y funciones de pérdida;
- gradiente descendente y backpropagation;
- frameworks base de deep learning;
- métricas y generalización;
- material de modelado avanzado sólo cuando refuerza el núcleo de deep learning;
- una introducción conceptual breve a RNN/LSTM como puente hacia UD6 y UD10.

No cubre ya como bloque activo:

- visión aplicada, YOLO, transfer learning y datasets de imagen: `08-vision-xai/`;
- NLP, embeddings, transformers, BERT y spaCy: `06-llm-agentes/`;
- series temporales: `10-series-temporales/`.

## Estructura actual

```text
01-teoria/
├── 01-fundamentos-redes-neuronales/
│   ├── Parte-I-Fundamentos/
│   └── Parte-II-RedesEspecializadas/
├── 02-frameworks-deep-learning/
├── 03-metricas-evaluacion/
└── README.md
```

## Ruta de lectura

1. [Fundamentos: bloques 01-09](01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Indice_Parte_I.md) — ruta canónica con apoyo opcional.
2. Frameworks, **Keras primero** y PyTorch después: [intro Keras](02-frameworks-deep-learning/frameworks-docs/introduccion/UD4_Intro_Keras.md) → [intro PyTorch](02-frameworks-deep-learning/frameworks-docs/introduccion/UD4_Intro_PyTorch.md) → [DataLoader](02-frameworks-deep-learning/frameworks-docs/introduccion/UD4_Intro_PyTorch_DataLoader.md) → [optimizadores](02-frameworks-deep-learning/frameworks-docs/optimizadores/OPTIMIZADORES_Teorico.md) → [comparativa](02-frameworks-deep-learning/002-Comparativa_Frameworks.md).
3. [Métricas con PyTorch y Keras](03-metricas-evaluacion/002-MetricasPytorchKeras.md) y [sobreajuste y subajuste](03-metricas-evaluacion/Underfit-Overfit_BiasVariance.md).

Después continúa con los [laboratorios canónicos](../03-practicas/laboratorios/README.md). Las conversaciones de diseño originales quedan archivadas en [`90-archivo/diseno-ud4-chats/`](../90-archivo/diseno-ud4-chats/README.md) como referencia docente.

## Nota de limpieza

Los `.html` generados se han eliminado de UD4 cuando existía fuente Markdown equivalente. La referencia activa debe ser Markdown, notebook o código fuente, no HTML derivado. El antiguo `modelado-avanzado-docs/` queda cerrado y archivado en `04-deep-learning/90-archivo/modelado-avanzado-docs/`.
