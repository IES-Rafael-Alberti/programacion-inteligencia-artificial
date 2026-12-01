# Comparativa de APIs de AutoML sobre `load_diabetes`

Antes de comparar herramientas, consulta [cuándo usar AutoML y cómo leer sus resultados](../../01-teoria/05i-casos-de-uso-automl.md).

Script de referencia para explicar, en una misma sesión, cómo expresar el
mismo protocolo antifuga con distintas herramientas de AutoML:

- **baseline**: `DummyRegressor` (mediana) como referencia.
- **pycaret**: AutoML con búsqueda en holdout fijo.
- **flaml**: AutoML ligero con validación explícita.
- **optuna**: optimización de hiperparámetros manual con pipeline
  `StandardScaler + Ridge`.
- **autogluon**: AutoML con `tuning_data` y modelos base, sin bagging ni
  stacking.

> Este ejemplo es **didáctico y comparativo de API**, no un benchmark. Los
> números sirven para ver que cada herramienta termina y produce un MAE, no
> para decidir cuál es "la mejor" en general.

## Protocolo común

1. Dataset: `sklearn.datasets.load_diabetes` (regresión), el mismo del
   respaldo de PyCaret. Aquí se carga con `scaled=False` para no aplicar
   el escalado global que trae por defecto; las cifras del respaldo no
   se pueden copiar a esta tabla.
2. Split determinista: ~60 % entrenamiento / 20 % validación / 20 % test.
3. Métrica externa: `mean_absolute_error` de scikit-learn.
4. El **test no participa** en búsqueda, selección ni ajuste de hiperparámetros.
5. Por defecto solo se imprime el MAE en **validación**; usar `--test-final`
   una vez cerradas las decisiones. Validación sirve para seleccionar, no
   para estimar de forma independiente el error del modelo elegido.

## Estructura

- `automl_comun.py`: CLI único con una rama por herramienta. Cada rama
  importa solo sus dependencias, de modo que puedes ejecutar cada una en un
  kernel o entorno separado sin mezclar paquetes incompatibles.

## Uso

Los comandos siguientes asumen que se ejecutan desde la raíz del repositorio
y que ya tienes instalados los entornos correspondientes. **No se definen ni
se instalan entornos nuevos aquí**; se reutilizan los existentes del módulo.

### Baseline

```bash
pixi run --environment ud3 python \
  03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py baseline
```

### PyCaret

```bash
pixi run --environment ud3-pycaret python \
  03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py pycaret
```

### FLAML

```bash
pixi run --environment ud3-flaml python \
  03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py flaml \
  --time-budget 30
```

### Optuna

Optuna **no está instalada** en los entornos actuales. Si decides añadirla,
úsala en un entorno aislado (por ejemplo, `ud3-optuna`) y ejecuta:

```bash
pixi run --environment ud3-optuna python \
  03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py optuna \
  --trials 20
```

### AutoGluon

AutoGluon **no está instalado** en los entornos actuales. Si decides añadirlo,
úsalo en un entorno aislado (por ejemplo, `ud3-autogluon`) y ejecuta:

```bash
pixi run --environment ud3-autogluon python \
  03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py autogluon \
  --time-budget 30
```

### Ver el MAE de test

Una vez fijados los candidatos, semilla y presupuesto, añade `--test-final`
a una ejecución de cierre. El comando vuelve a entrenar con esa configuración:
no carga una ejecución anterior. Una búsqueda limitada por tiempo puede
explorar otro número de configuraciones al repetirse. El test no interviene
en esa búsqueda ni se consulta para hacer más cambios.

```bash
pixi run --environment ud3-flaml python \
  03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py flaml \
  --time-budget 30 --test-final
```

## Matriz de decisión

| Herramienta | Controla la búsqueda | Controla el preprocesado | Modelos disponibles | Cuándo usar | Coste |
|---|---|---|---|---|---|
| **Baseline** | Ninguno | Ninguno | Mediana/constante | Referencia rápida y obligatoria | Despreciable |
| **PyCaret** | AutoML interno (`compare_models`) | Pipeline automático + opciones de setup | Amplio catálogo de modelos tabulares | Exploración rápida de muchos algoritmos | Medio; requiere entorno aislado por dependencias |
| **FLAML** | Presupuesto de tiempo y lista de estimadores | Mínimo; espera datos numéricos preparados | Limitado por `estimator_list` | Cuando se quiere un AutoML ligero y un control explícito del tiempo | Bajo |
| **Optuna** | Tú defines el objetivo y el espacio | Tú defines el pipeline (`StandardScaler + Ridge`) | Los que programes | Para ajustar hiperparámetros de un pipeline concreto | Medio; depende de `n_trials` |
| **AutoGluon** | AutoML interno con `tuning_data` | Automático para tabulares | Catálogo amplio (`GBM`, `CAT`, `XGB`, `RF`, `XT`, `LR`...) | Cuando se busca robustez con datos tabulares y se dispone de tiempo | Medio-alto; bagging/stacking aumentan el coste |

## Límites de temporización y recursos

Los valores por defecto están pensados para una demostración corta, no para
encontrar el mejor modelo posible:

- **PyCaret:** dos candidatos fijos (regresión lineal y Ridge).
- `--time-budget`: 30 s para FLAML y AutoGluon. Es un presupuesto de búsqueda,
  no un límite estricto del proceso completo.
- `--trials`: 20 ensayos para Optuna.

Puedes reducirlos para comprobar que el flujo funciona (`--time-budget 10`,
`--trials 5`) o aumentarlos si quieres una búsqueda más profunda, siempre
sin mirar el test hasta el final.

## Notas antifuga

- **PyCaret**: el parámetro `test_data` del `setup` es el conjunto de
  **validación**, nunca el test final. Con `cross_validation=False`,
  `compare_models` ordena candidatos usando ese holdout fijo.
- **FLAML**: se usa `eval_method='holdout'` con `X_val` e `y_val` explícitos y
  se desactiva el reajuste final con datos de validación.
- **Optuna**: el objetivo se calcula en validación. El pipeline escogido se
  ajusta solo en entrenamiento y es el que se evalúa en test.
- **AutoGluon**: se entrena con `tuning_data=val_df`; bajo este protocolo se
  desactivan bagging, stacking y el ensemble ponderado. El MAE se recalcula fuera con
  scikit-learn porque AutoGluon puede tratar el error internamente con signo
  negativo.

## Estado de verificación

- `baseline`: probado en entorno `ud3`.
- `flaml`: probado en entorno `ud3-flaml`.
- `pycaret`: probado en entorno `ud3-pycaret`.
- `optuna`: **no probado**; requiere instalar Optuna en un entorno aislado.
- `autogluon`: **no probado**; requiere instalar AutoGluon en un entorno
  aislado.
