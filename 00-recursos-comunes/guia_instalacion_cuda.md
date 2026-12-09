# Preparación para el taller de GPU — lunes 14 de diciembre

**Antes de clase, solo lee y comprueba:** no instales ni actualices nada, no solicites permisos de administrador y no cambies la configuración del equipo. Si algo falla o no puedes consultar un dato, anótalo; lo revisaremos en clase. Esta lectura puede compartirse como preparación, pero **no es una receta de instalación garantizada**: no se ha validado de principio a fin en los Windows del aula.

## 1. Windows del aula: qué comprobar

Abre PowerShell normal, sin administrador. Ejecuta cada línea por separado:

```powershell
[System.Environment]::OSVersion.VersionString
wsl --list --verbose
nvidia-smi
```

Anota la versión de Windows, si aparece alguna distribución y su versión de WSL, el modelo de GPU y la versión del controlador NVIDIA. Si un comando no existe o da error, anota el mensaje sin intentar solucionarlo. También puedes buscar el modelo de GPU en **Administrador de dispositivos → Adaptadores de pantalla**.

Si ya tienes una distribución Linux en WSL, puedes abrirla y ejecutar allí `nvidia-smi` para comprobar si ve la GPU. No instales ni inicies la instalación de WSL si no está disponible.

## 2. Si traes un portátil Linux

En una terminal normal, sin `sudo`, ejecuta:

```bash
cat /etc/os-release
nvidia-smi
```

Anota la distribución y su versión, el modelo de GPU y la versión del controlador. Si `nvidia-smi` falla, anota el mensaje; no demuestra por sí solo cuál es la causa. Si no conoces el modelo, puedes consultarlo en la información gráfica del sistema.

## 3. Qué traer y qué significa

Trae el portátil y su cargador si vas a utilizarlo, junto con tus notas o capturas de las comprobaciones: sistema y versión, modelo de GPU, versión del controlador y, en Windows, resultado de WSL. **Antes de compartir, elimina nombres de usuario, rutas personales, números de serie, UUID, procesos y cualquier otro dato sensible**; basta con los datos anteriores y los mensajes de error relevantes. No hacen falta contraseñas.

- El **controlador NVIDIA** permite al sistema usar la GPU. Las bibliotecas de ejecución CUDA permiten ejecutar programas CUDA y pueden estar incluidas en el entorno elegido.
- `nvidia-smi` muestra la versión CUDA compatible con el controlador, **no prueba que el CUDA Toolkit esté instalado**. El compilador `nvcc --version`, si existe, informa de la versión de ese compilador/toolkit; no es la misma comprobación. Que `nvcc` no aparezca tampoco demuestra que RAPIDS no pueda funcionar.
- Según la [guía oficial de RAPIDS](https://docs.rapids.ai/install/), la vía documentada para Windows es **Windows 11 con Ubuntu en WSL2**, no una instalación nativa de RAPIDS en Windows; en Linux se usa una distribución compatible. La versión actual requiere GPU NVIDIA con capacidad de cómputo 7.0 o superior: comprobaremos el modelo en la [lista de NVIDIA](https://developer.nvidia.com/cuda-gpus). La compatibilidad también depende de la versión elegida, el controlador y el entorno.

## 4. Durante la sesión: decidir antes de instalar

Con el profesor comprobaremos el hardware, la versión y los permisos del aula. Para elegir versiones y método, usaremos el [selector oficial de RAPIDS](https://docs.rapids.ai/install/#selector) y sus requisitos, no comandos antiguos copiados de otra instalación. En WSL2, el controlador NVIDIA se instala en **Windows**: **no se instala un controlador NVIDIA de Linux dentro de WSL** ([NVIDIA: CUDA en WSL](https://docs.nvidia.com/cuda/wsl-user-guide/index.html#cuda-support-for-wsl-2)).

No es obligatorio instalar un CUDA Toolkit en todo el sistema para todos los métodos: revisaremos los requisitos del método seleccionado; la guía oficial exige un toolkit compatible para su método pip. Cualquier instalación se hará únicamente si procede y con la autorización correspondiente.

Si no hay GPU compatible, acceso o tiempo para prepararla, continuaremos con la alternativa de **CPU y scikit-learn** propuesta en clase; no hace falta bloquear la actividad.

## 5. Después de preparar el entorno: prueba breve

Solo cuando el entorno con cuDF y cuML esté preparado, ejecuta esto en una celda Python de ese entorno (en Windows, dentro de WSL2):

```python
import cudf
from cuml.linear_model import LinearRegression

datos = cudf.DataFrame({"x": [1.0, 2.0, 3.0, 4.0],
                        "y": [2.0, 4.0, 6.0, 8.0]})
print("Suma cuDF:", datos["x"].sum())
modelo = LinearRegression()
modelo.fit(datos[["x"]], datos["y"])
print("Predicciones cuML:", modelo.predict(datos[["x"]]))
```

Debe mostrar una suma de **10** y predicciones aproximadamente **2, 4, 6, 8**. Si aparece un error, guarda el mensaje sin datos sensibles y consulta al profesor; que `nvidia-smi` funcione no garantiza que las bibliotecas estén bien configuradas. La prueba usa las API documentadas de [cuDF](https://docs.rapids.ai/install/#wsl2-conda) y [cuML `LinearRegression`](https://docs.rapids.ai/api/cuml/stable/api/generated/cuml.linear_model.LinearRegression/). Se ha comprobado su sintaxis, pero **no se ha ejecutado en una GPU ni validado en los equipos del aula**.
