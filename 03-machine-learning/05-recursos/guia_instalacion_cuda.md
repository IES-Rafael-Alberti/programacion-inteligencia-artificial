# Guía práctica: Verificación e Instalación de Drivers NVIDIA y CUDA Toolkit

Esta guía está diseñada para que cualquier alumno pueda comprobar si dispone del entorno de cómputo en GPU listo y, en caso contrario, instalar los controladores (drivers) y el toolkit de CUDA necesario para desarrollo técnico y Deep Learning.

---

## 1. Concepto previo fundamental: Driver vs CUDA Toolkit

Antes de tocar la terminal o descargar paquetes, conviene distinguir dos capas esenciales:

1. **NVIDIA Driver (Controlador):** Comunica el sistema operativo con la tarjeta gráfica física. Proporciona la utilidad `nvidia-smi` y la versión máxima de CUDA que el hardware soporta en tiempo de ejecución (*CUDA Driver API*).
2. **CUDA Toolkit:** Conjunto de compiladores (`nvcc`), cabeceras C/C++, librerías de desarrollo (cuBLAS, cuDNN, etc.) y herramientas para compilar y ejecutar código GPU (*CUDA Runtime API*).

> **Regla de oro:** Sin un driver funcional no hay cómputo posible. El driver siempre se comprueba e instala en primer lugar.

---

## 2. Fase de comprobación previa

Antes de instalar nada, ejecute las siguientes comprobaciones para determinar el estado actual de su equipo.

### Paso 2.1: Comprobar el Driver NVIDIA

Abra una consola (PowerShell en Windows, Terminal en Linux) y ejecute:

```bash
nvidia-smi
```

#### Interpretación del resultado:
- **Salida correcta:** Aparece una tabla con el modelo de GPU, uso de memoria, versión de driver instalada (ej. `550.54`) y `CUDA Version: XX.X` (es la versión máxima soportada por el driver, no necesariamente indica que el toolkit esté instalado).
  - *Acción:* Puede pasar directamente al Paso 2.2.
- **Error ("comando no encontrado" / "command not found" / error de comunicación):**
  - No hay driver instalado o el módulo del kernel/servicio está roto.
  - *Acción:* Debe instalar primero el driver NVIDIA (ver Sección 3 para Windows o Sección 4 para Linux).

---

### Paso 2.2: Comprobar el CUDA Toolkit

Compruebe si el compilador de CUDA está registrado en el `PATH` del sistema:

```bash
nvcc --version
```

#### Interpretación del resultado:
- **Salida correcta:** Muestra algo similar a:
  ```text
  nvcc: NVIDIA (R) Cuda compiler driver
  Cuda compilation tools, release 12.4, V12.4.131
  ```
  - *Acción:* Su entorno ya dispone de CUDA Toolkit. No requiere instalación adicional a menos que necesite una versión distinta específica.
- **Error ("nvcc: command not found" o no reconocido):**
  - El toolkit no está instalado, o bien está instalado en disco pero sus binarios no se han añadido a las variables de entorno (`PATH`).
  - *Acción:* Proceder con la instalación de CUDA Toolkit (Sección 3 para Windows, Sección 4 para Linux).

---

## 3. Instalación en Windows 10 / 11

### 3.1. Drivers NVIDIA en Windows
1. Descargue el instalador oficial desde el portal de NVIDIA:
   - [Portal oficial de drivers NVIDIA](https://www.nvidia.com/Download/index.aspx)
   - Seleccione la serie de su tarjeta gráfica (GeForce, RTX, Quadro, etc.) y elija el tipo de driver **Studio** (más estable para cómputo) o **Game Ready**.
2. Ejecute el asistente `.exe` seleccionando instalación estándar (Express) y reinicie el equipo.
3. Vuelva a ejecutar `nvidia-smi` en PowerShell para verificar.

---

### 3.2. CUDA Toolkit en Windows
1. Acceda a la descarga del toolkit oficial:
   - [NVIDIA CUDA Toolkit Archive / Downloads](https://developer.nvidia.com/cuda-downloads)
2. Seleccione: **Operating System: Windows** $\rightarrow$ **Architecture: x86_64** $\rightarrow$ **Version: 10 / 11** $\rightarrow$ **Installer Type: exe (local)**.
3. Ejecute el instalador `.exe`.
   - **Nota recomendada:** Si ya instaló el driver más reciente en el paso 3.1, seleccione instalación personalizada (**Custom**) y desmarque la casilla de sobrescribir el componente *Display Driver*, instalando únicamente *CUDA Documentation, Development, Samples y Runtime*.
4. **Verificación de variables de entorno:**
   El instalador añade automáticamente las rutas al sistema. Cierre todas las terminales abiertas, abra una nueva ventana de PowerShell y verifique:
   ```powershell
   nvcc --version
   ```
   Si no lo detecta, compruebe que en las *Variables de entorno del sistema* (`PATH`) figure la entrada:
   `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\vXX.X\bin`

---

## 4. Instalación en Linux

NVIDIA publica repositorios oficiales y paquetes nativos para las principales familias de distribuciones. Se detalla a continuación el método recomendado por orden de prioridad.

---

### 4.1. Distribuciones basadas en Debian / Ubuntu (`.deb` vía repositorios oficiales NVIDIA)

Este es el método oficial más limpio y mantenible mediante el gestor `apt`.

#### A. Preparación e instalación de dependencias base
```bash
sudo apt update
sudo apt install -y build-essential linux-headers-$(uname -r)
```

#### B. Añadir el repositorio oficial de NVIDIA (ejemplo Ubuntu 22.04 / 24.04)
1. Instale la clave del keyring de NVIDIA:
   ```bash
   # Sustituya "ubuntu2204" por "ubuntu2404" o "debian12" según corresponda
   DISTRO="ubuntu2204"
   ARCH="x86_64"
   
   wget https://developer.download.nvidia.com/compute/cuda/repos/${DISTRO}/${ARCH}/cuda-keyring_1.1-1_all.deb
   sudo dpkg -i cuda-keyring_1.1-1_all.deb
   sudo apt update
   ```

#### C. Instalación de Driver y CUDA Toolkit
Puede instalar el driver y el toolkit de forma conjunta o individual:

```bash
# 1. Instalar drivers propietarios NVIDIA recomendados desde el repo:
sudo apt install -y cuda-drivers

# 2. Instalar el toolkit completo de CUDA:
sudo apt install -y cuda-toolkit
```

*Nota:* Reinicie el sistema tras instalar los controladores:
```bash
sudo reboot
```

---

### 4.2. Distribuciones basadas en Red Hat / Fedora / Rocky / openSUSE (`.rpm`)

Para distribuciones que emplean gestores de paquetes RPM (`dnf` o `zypper`).

#### En RHEL / Rocky Linux / AlmaLinux:
```bash
DISTRO="rhel9"
ARCH="x86_64"

sudo dnf config-manager --add-repo https://developer.download.nvidia.com/compute/cuda/repos/${DISTRO}/${ARCH}/cuda-${DISTRO}.repo
sudo dnf clean all
sudo dnf -y module install nvidia-driver:latest-dkms
sudo dnf -y install cuda-toolkit
```

#### En openSUSE / SLES (`zypper`):
```bash
DISTRO="opensuse15"
ARCH="x86_64"

sudo zypper addrepo https://developer.download.nvidia.com/compute/cuda/repos/${DISTRO}/${ARCH}/cuda-${DISTRO}.repo
sudo zypper refresh
sudo zypper install -y cuda-toolkit
```

---

### 4.3. Método Universal: Instalador independiente `.run` (Cualquier distribución Linux)

Si la distribución no dispone de repositorios oficiales empaquetados (o para entornos aislados), NVIDIA proporciona un instalador universal binario ejecutable (`.run`).

> **Advertencia:** El instalador `.run` compila módulos del kernel directamente contra el sistema. Requiere desactivar controladores libres previos (`nouveau`) y tener instaladas las cabeceras del kernel.

1. **Instalar dependencias de compilación del kernel:**
   - En Debian/Ubuntu: `sudo apt install -y build-essential linux-headers-$(uname -r)`
   - En Arch Linux: `sudo pacman -S base-devel linux-headers`
2. **Descargar el instalador oficial:**
   Descargue desde el sitio de NVIDIA el instalador local `.run` para su arquitectura. Ejemplo:
   ```bash
   wget https://developer.download.nvidia.com/compute/cuda/12.4.1/local_installers/cuda_12.4.1_550.54.15_linux.run
   ```
3. **Ejecutar el instalador:**
   ```bash
   sudo sh cuda_12.4.1_550.54.15_linux.run
   ```
4. **Opciones del asistente de texto (TUI):**
   - Acepte los términos de la licencia (`accept`).
   - Si ya dispone de drivers instalados y operativos (`nvidia-smi` funciona), **desmarque** la casilla `[X] Driver` pulsando la barra espaciadora.
   - Deje marcado `CUDA Toolkit` y seleccione `Install`.

---

### 4.4. Configuración obligatoria de variables de entorno en Linux

En Linux, los paquetes de CUDA instalan el software bajo `/usr/local/cuda` (o `/usr/local/cuda-XX.X`), pero habitualmente no añaden los binarios al `PATH` global del usuario de forma automática.

Edite su archivo de configuración de shell (`~/.bashrc` o `~/.zshrc`):

```bash
echo 'export PATH=/usr/local/cuda/bin:$PATH' >> ~/.bashrc
echo 'export LD_LIBRARY_PATH=/usr/local/cuda/lib64:$LD_LIBRARY_PATH' >> ~/.bashrc
source ~/.bashrc
```

Compruebe la activación ejecutando:
```bash
nvcc --version
```

---

## 5. Matriz de verificación final para el alumno

Una vez completado el proceso, confirme que su estación de trabajo cumple los siguientes tres puntos:

| Comprobación | Comando | Resultado esperado |
| :--- | :--- | :--- |
| **1. Driver GPU** | `nvidia-smi` | Tabla con detalles de la GPU y versión de driver activa. |
| **2. Compilador CUDA** | `nvcc --version` | Muestra la versión del compilador instalada (`release XX.X`). |
| **3. Cómputo en Python (Opcional)** | `python3 -c "import torch; print(torch.cuda.is_available())"` | Debe imprimir `True`. |

---

## 6. Resolución de problemas comunes (Troubleshooting)

- **`nvidia-smi: command not found` tras reiniciar:**
  - En Linux con Secure Boot habilitado: Secure Boot bloquea módulos no firmados del kernel. Firme las claves del módulo MOK o desactive Secure Boot temporalmente en la UEFI/BIOS para validar.
- **Conflicto con Nouveau en Linux:**
  - Si el driver NVIDIA falla al cargar, desactive el driver libre nouveau creando `/etc/modprobe.d/blacklist-nouveau.conf`:
    ```text
    blacklist nouveau
    options nouveau modeset=0
    ```
    Actualice el initramfs (`sudo update-initramfs -u`) y reinicie.
- **`nvcc --version` falla pero el driver funciona:**
  - El driver y el toolkit son paquetes separados. Verifique si el directorio `/usr/local/cuda/bin` existe. Si existe, falta configurar el `PATH` (Sección 4.4). Si no existe, falta instalar el paquete del toolkit.
