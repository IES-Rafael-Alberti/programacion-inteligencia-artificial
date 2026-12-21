# Ensayo de MovieLens 32M en el aula

**Prueba el sistema que ya esté arrancado.** Con Python 3.8 o posterior, el kit funciona sin red, sin instalar paquetes y sin permisos de administrador. El ensayo sirve para elegir el volumen de datos del capstone, no para evaluar al alumnado.

## Preparación y traslado

1. Lleva `capstone-movielens-aula.zip` en un USB o disco autorizado. Copia el paquete al puesto y extrae allí **solo el ZIP exterior**, en una carpeta local escribible (por ejemplo, `Prueba MovieLens`). Reserva unos 500 MB si dejas las dos copias en el puesto. No ejecutes el ensayo desde el USB: queremos medir el equipo de aula.
2. Comprueba en esa carpeta que `ensayo_movielens.py` y `ml-32m.zip` están juntos. **No extraigas ni modifiques `ml-32m.zip`**: conserva dentro el README y la licencia originales de GroupLens.
3. Abre esa carpeta en el explorador de archivos. Abre la terminal desde la carpeta si el explorador lo permite. Si no, abre una terminal y usa `cd "ruta completa a la carpeta"` con la ruta real entre comillas.
4. Usa únicamente el sistema operativo ya arrancado. No cambies BIOS ni fuerces un arranque dual.

## 1. Comprobar el puesto

En Windows, abre PowerShell en la carpeta:

```powershell
py -3 --version
py -3 ensayo_movielens.py --self-test
```

Si `py -3` no funciona, prueba `python --version` y, **solo si muestra una versión real de Python 3.8 o posterior**, usa `python ensayo_movielens.py --self-test` y sustituye `py -3` por `python` en el ensayo. Si se abre la tienda o no arranca Python real, cambia de puesto.

En Linux, abre una terminal en la carpeta:

```bash
python3 --version
python3 ensayo_movielens.py --self-test
```

Se necesita Python 3.8 o posterior. Si no está disponible, cambia de puesto. No uses `pip` ni instales paquetes. La autoprueba crea un ZIP sintético temporal; no necesita el ZIP de datos.

## 2. Ejecutar el ensayo completo

Si la autoprueba pasa, aprovecha el puesto libre y ejecuta el ensayo en la misma visita. Usa el segundo día para repetir en otro puesto o en el otro sistema si ya está arrancado en algún equipo.

En Windows:
```powershell
py -3 ensayo_movielens.py --dataset ml-32m.zip
```

En Linux:

```bash
python3 ensayo_movielens.py --dataset ml-32m.zip
```

Espera a que vuelva el cursor: el ensayo puede tardar varios minutos sin mostrar progreso. Guarda `resultado.json` con una copia de `REGISTRO-AULA.md` por puesto. No sobrescribe resultados: antes de repetir, renombra el JSON anterior o usa `--output resultado-dia2.json`. Si falla, anota el mensaje y comprueba que el ZIP esté junto al script y la carpeta sea escribible. No vuelques valoraciones ni datos personales.

Durante la ejecución, observa si es posible el uso máximo aproximado de memoria en Administrador de tareas (Windows) o en el monitor del sistema (Linux), y anótalo como observación manual. El programa no mide memoria.

## 3. Interpretar el resultado

El programa hace dos lecturas secuenciales del ZIP, sin cargar todas las valoraciones: entrenamiento antes del 01/01/2022 UTC, validación hasta antes del 01/01/2023 UTC y test desde ese instante. Ajusta las medias de usuario y película con diez observaciones de media global; sin historial usa la media global. Solo calcula RMSE de validación; **no hace predicciones en test**. El recuento de usuarios sin historial cuenta valoraciones de validación, no usuarios distintos.

Referencia de una ejecución anterior en Linux: train 30.293.045, validación 913.105, test 794.054; 616.556 valoraciones de usuarios sin historial; RMSE global 1,085951, usuario 1,062195 y película 1,009815; 148 s. El tiempo y el entorno pueden variar. El profesor confirmó que MovieLens funcionó en un puesto Windows del alumnado; no se dispone de sus mediciones.

Si los recuentos difieren, comprueba el ZIP antes de comparar tiempos. Si el ensayo consume demasiado tiempo o recursos en un puesto típico, prueba después con una muestra reproducible. Si va bien, conserva la edición completa como candidata y mide todavía un ajuste representativo: estas medias no miden el coste de entrenar un modelo más complejo. `LISTA-PROVISIONAL-CAPSTONE.md` recoge la propuesta que se comentará en clase.

## 4. Entrenar el primer modelo personalizado

Si el ensayo anterior ya funcionó en ese puesto, no hace falta repetirlo. Desde la misma carpeta, ejecuta la autoprueba del modelo y luego el ajuste completo.

Windows:

```powershell
py -3 entrenar_movielens.py --self-test
py -3 entrenar_movielens.py --dataset ml-32m.zip --output resultado-modelo.json
```

Linux:

```bash
python3 entrenar_movielens.py --self-test
python3 entrenar_movielens.py --dataset ml-32m.zip --output resultado-modelo.json
```

El modelo parte de la **media suavizada de la película** y añade un ajuste por usuario: cuánto suele puntuar por encima o por debajo de esa referencia. Ambos ajustes se aprenden únicamente de las valoraciones de entrenamiento. Sin historial del usuario, el modelo vuelve a la referencia de la película. Usa los mismos cortes temporales del ensayo anterior y tres pasadas por el ZIP; no requiere GPU. Es un primer modelo, no una prueba del coste de modelos más complejos.

Guarda `resultado-modelo.json`: contiene el tiempo de ajuste y el de validación por separado, así como el error global y el error para usuarios con y sin historial. La comparación se hace con la media por película en las mismas filas de validación. No se puntúa el test final. Si puedes, anota también la memoria máxima observada; para repetir usa otro nombre de salida.

## Lista por puesto

- [ ] Sistema ya arrancado y carpeta local escribible con espacios.
- [ ] Versión de Python anotada; autoprueba superada.
- [ ] ZIP original intacto junto al script; ensayo terminado sin conexión.
- [ ] JSON guardado sin sobrescribir y registro completado.
- [ ] Tiempo, incidencias y, si se observó, memoria anotados.

Opcionalmente, antes del traslado, contrasta el SHA-256 del ZIP original con `e4a68655d7386b8f95f2f2424b2ff975dfdd15ffd59e0d864a14dca43e99d6ee`. La comprobación no es necesaria para la autoprueba.
