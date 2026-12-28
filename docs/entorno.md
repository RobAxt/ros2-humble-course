# Entorno de escritorio

[Guía rápida de comandos](CHEATSHEET.md) · [PDF A4](CHEATSHEET.pdf)

Seguí la [instalación de la clase 01](clases/01.md). Los alias entrar, tortuga y teclado heredan el entorno predeterminado y pueden comunicarse fuera del aula. En escritorio lanzá `make sim` y `make mando` desde el host, en ventanas separadas. En otra, entrá a Consultas con `make aula`. Si no tenés pantalla o GPU, elegí [la consola](#consola) antes de configurar el escritorio.

## 1. 🧩 Qué estamos armando

**ROS 2** es un conjunto de herramientas y bibliotecas para construir programas de robótica. **Humble** identifica la distribución de ROS 2 elegida. **TurtleSim** es un simulador sencillo para practicar cómo se comunican esos programas. La tortuga representa un objeto que puede desplazarse y girar.

**Docker** permite ejecutar esos programas con sus dependencias dentro de un entorno separado que comparte el núcleo de Linux con tu PC. Para esta práctica no hace falta instalar ROS 2 directamente en la PC ni importar una máquina virtual.

| Concepto | Qué significa en este proyecto |
|---|---|
| Imagen | Plantilla con programas y configuración. Partimos de `ros:humble` y construimos `curso-ros2:humble`. |
| Contenedor | Instancia de la imagen en la que se ejecutan los programas. Se puede detener, arrancar o reemplazar. |
| Servicio | Nombre que usa Docker Compose para administrar el contenedor. Acá se llama `humble`. |
| Docker Compose | Herramienta que lee `compose.yaml` para saber cómo ejecutar el servicio. |
| Make | Programa que lee el archivo `Makefile` y permite ejecutar tareas con nombres cortos. |
| Workspace | Carpeta de trabajo donde vas a guardar tus proyectos de ROS 2. Acá se llama `ros2_ws`. |

La ventana aparece en el escritorio de tu PC aunque TurtleSim se ejecute dentro del contenedor. Para lograrlo se comparten una conexión con la pantalla, una autorización de acceso y los dispositivos gráficos de Linux.

## 2. 🛠️ Preparar la PC

Esta versión está pensada para **Linux con escritorio gráfico, Docker Engine local, Compose v2 o superior y dispositivos gráficos en `/dev/dri`**. El caso de referencia es Ubuntu con gráfica Intel. Usá una terminal de la sesión gráfica local, sin anteponer `sudo` a `make`.

### 2.1 Comprobar Docker y las herramientas

🖥️ **PC** · Abrí una terminal con `Ctrl + Alt + T` en Ubuntu.

```bash
docker --version
docker compose version
docker ps
make --version
command -v xauth
```

✅ Las dos primeras órdenes muestran las versiones. `docker ps` debe devolver una tabla, aunque esté vacía. Eso comprueba que tu usuario puede comunicarse con Docker. La última orden debería mostrar una ruta como `/usr/bin/xauth`.

Si falta Docker, seguí la [guía de instalación de Docker Engine para Ubuntu](https://docs.docker.com/engine/install/ubuntu/) y verificá el [acceso de tu usuario a Docker](https://docs.docker.com/engine/install/linux-postinstall/). Si `docker ps` falla, resolvé ese problema antes de continuar.

Para instalar las herramientas auxiliares en Ubuntu, ejecutá en la PC:

```bash
sudo apt update
sudo apt install make xauth git
```

`sudo` pide permisos administrativos para instalar paquetes del sistema. Es normal que al escribir la contraseña no se vean caracteres. Estos comandos no instalan Docker.

### 2.2 Comprobar pantalla y GPU

🖥️ **PC**

```bash
echo "$DISPLAY"
ls -l /dev/dri/
getent group video
getent group render
```

`DISPLAY` identifica la pantalla donde se abrirá la ventana. Un valor habitual es `:0`. Puede ser otro. La GPU es el procesador gráfico y Linux ofrece archivos especiales para que los programas puedan utilizarla.

Ejemplo de identificación de dispositivos

| Dispositivo | Grupo | GID | Para qué sirve |
|---|---|---:|---|
| `/dev/dri/card1` | `video` | 44 | Interfaz primaria del dispositivo gráfico. |
| `/dev/dri/renderD128` | `render` | 110 | Permite solicitar operaciones de renderizado a la GPU. |

El **GID** es el número con el que Linux identifica a un grupo. El nombre y el número pueden variar en otras computadoras. El script consulta los propietarios de los archivos para obtener los números reales. La selección de dispositivos se explica en la sección 6.

⚠️ Si `DISPLAY` está vacío o falta alguno de los dos tipos de dispositivo, revisá la sección 7. El inicio gráfico exige esos recursos incluso si después querés probar el renderizado por CPU.
## 3. Obtener el proyecto

Seguí los pasos de clonación del [inicio](../README.md). Si ya tenés una copia, revisá `git status` y respaldá tus cambios y prácticas antes de actualizar.

## 4. 🚀 Primer arranque y prueba gráfica

🖥️ **PC** · Para una instalación nueva:

```bash
make iniciar
```

Si venís de una versión anterior y querés aplicar cambios de dispositivos o permisos, usá `make relanzar` en lugar de `make iniciar`. **Relanzar reemplaza el contenedor**. Leé la sección 5 si guardaste archivos fuera del workspace.

La primera construcción descarga la imagen base e instala los paquetes. Necesita Internet y puede demorar varios minutos. En construcciones posteriores Docker puede reutilizar pasos anteriores. Cuando vuelva el indicador de la terminal, ejecutá:

```bash
make estado
make gpu
```

✅ En el estado buscá el servicio `humble` en ejecución. En el diagnóstico, leé estos datos por separado:

| Dato | Qué comprueba |
|---|---|
| `Devices` incluye `/dev/dri` | Docker recibió la configuración de dispositivos. |
| `Groups` incluye `44` y `110` en el ejemplo | Docker recibió los grupos adicionales. El orden no importa. |
| `id` y `ls -l /dev/dri` | El usuario dentro del contenedor tiene los grupos y puede ver los dispositivos. Pueden aparecer números en vez de nombres. |
| `OpenGL renderer string` | Identifica quién dibuja. El nombre depende de tu GPU. `llvmpipe` o `softpipe` indican uso de CPU. |

<a id="render"></a>

X11 conecta la aplicación con la pantalla. DRM es la interfaz del núcleo para los dispositivos gráficos. `glxinfo -B` consulta la implementación gráfica OpenGL de la sesión. Un resultado `direct rendering: Yes` por sí solo no acredita aceleración por hardware. Verificá también el nombre del renderizador. El diagnóstico detecta varios casos de software conocidos, pero no certifica el rendimiento de todas las aplicaciones.

Para observar el simulador, seguí la [clase 02](clases/02.md).

## 5. 💾 Qué queda guardado

Hay dos rutas que apuntan a la misma carpeta. Docker llama a esta conexión *bind mount*.

| 🖥️ Ruta en la PC, desde el proyecto | 🐳 Ruta en el contenedor |
|---|---|
| `./ros2_ws` | `/home/ubuntu/ros2_ws` |
| `./curso` | `~/curso` → `/curso` (solo lectura) |
| `./ros2_ws/src` | `/home/ubuntu/ros2_ws/src` |

Para comprobarlo, iniciá el servicio y entrá con `make aula`. En el contenedor ejecutá:

```bash
cd ~/ros2_ws
printf 'Mi primera prueba de ROS 2\n' >> prueba-ros2.txt
exit
```

🖥️ **PC** · Desde la carpeta del proyecto:

```bash
cat ros2_ws/prueba-ros2.txt
```

✅ Vas a leer la línea que escribiste dentro del contenedor. `>>` agrega una línea al final del archivo. El archivo sigue en tu PC incluso si se reemplaza el contenedor.

| Qué modificás | Tras detener y arrancar el mismo contenedor | Tras recrearlo |
|---|---|---|
| Código dentro de `ros2_ws` | Se conserva | Se conserva si usás la misma carpeta del host |
| Archivos creados en `/home/ubuntu` fuera de la carpeta compartida | Se conservan | Se pierden los cambios manuales |
| Paquetes instalados a mano dentro del contenedor | Se conservan | Se pierden los cambios manuales |
| Paquetes declarados en el Dockerfile | Disponibles | Disponibles al construir correctamente la imagen |
| Programas en ejecución y posición de la tortuga | Se interrumpen | Se reinician al lanzar la práctica de nuevo |

**Para incorporar una herramienta en forma permanente**, agregá el nombre del paquete a la lista de `apt-get install` en el Dockerfile, guardá el archivo y ejecutá `make relanzar`. Para el código propio, usá `ros2_ws/src` y hacé copias de seguridad. El `.gitignore` de este proyecto permite versionar los paquetes de `ros2_ws/src` y excluye las salidas de compilación y los ejercicios de `ros2_ws/practicas`.

## 6. 🔎 Cómo funciona cada archivo

### 🏗️ Dockerfile · Construir la imagen

Docker ejecuta instrucciones en orden para preparar la imagen. Estas son las decisiones concretas del proyecto.

1. `FROM ros:humble` selecciona la base con ROS 2. El nombre `curso-ros2:humble` de la imagen resultante se define en Compose.
2. `ARG HOST_UID` y `ARG HOST_GID` reciben los identificadores numéricos del usuario y grupo de la PC. Alinearlos ayuda a que puedas editar los archivos compartidos desde ambos lados.
3. `apt-get update` actualiza el catálogo de paquetes. `apt-get install` incorpora las herramientas de la tabla siguiente. Finalmente se borra el catálogo descargado para reducir el tamaño de la imagen.
4. `groupadd` y `useradd` preparan el usuario `ubuntu`. Si el GID principal ya existe, se reutiliza. El usuario pertenece al grupo sudo, pero la imagen no configura contraseña. Para una tarea administrativa puntual podés ejecutar en la PC `docker compose -f compose.yaml exec -u root humble bash` y salir con `exit`.
5. `.bashrc` carga `/opt/ros/humble/setup.bash` al abrir una terminal interactiva. Ese archivo prepara las rutas para encontrar comandos, paquetes y bibliotecas. Las tareas de TurtleSim lo cargan explícitamente porque ejecutan una terminal no interactiva.
6. `HOME` y `WORKDIR` apuntan a `/home/ubuntu`. `XDG_RUNTIME_DIR` apunta a una carpeta privada con permisos `700`, accesible solo por su dueño, para archivos temporales de la sesión gráfica.
7. `ros2 pkg prefix turtlesim` comprueba durante la construcción que ROS encuentra el paquete. Todavía no abre ventanas ni comprueba la GPU.
8. `CMD ["/bin/bash"]` establece el proceso inicial. Compose mantiene abierta la entrada y asigna una terminal para que Bash siga activo. Después se pueden ejecutar varias tareas en ese mismo contenedor.

| Paquete | Función |
|---|---|
| `ros-humble-desktop-full` | Conjunto de herramientas de escritorio, desarrollo y simulación de ROS 2. |
| `ros-humble-turtlesim` | Simulador y teleoperación de la tortuga. |
| `mesa-utils` | Utilidades de diagnóstico gráfico, entre ellas `glxinfo`. |
| `libgl1-mesa-dri` | Controladores Mesa utilizados por aplicaciones OpenGL. |
| `xauth` | Manejo de autorizaciones X11. También se necesita en la PC. |
| `vim` y `sudo` | Editor de texto y herramienta para ejecutar órdenes con privilegios cuando esté autorizada. |

### ⚙️ compose.yaml · Ejecutar el servicio

| Opción | Qué hace y por qué importa |
|---|---|
| `build.context` | Indica dónde buscar el Dockerfile. El punto representa la carpeta del proyecto. |
| `devices` | Comparte `/dev/dri` con lectura y escritura. Incluye los dispositivos gráficos de esa carpeta. |
| `group_add` | Agrega los GID necesarios para que `ubuntu` use los dispositivos. Ver el archivo y tener permiso para abrirlo son dos comprobaciones distintas. |
| `network_mode: host` | El contenedor comparte la red de la PC. Facilita el descubrimiento entre nodos ROS 2, aunque la conectividad también depende de la red, el dominio ROS y el firewall. |
| `restart: always` | Docker puede volver a iniciar el servicio si se interrumpe o si se reinicia el motor. Tras reiniciar la PC puede ser necesario renovar la autorización gráfica con `make iniciar`. |
| `stdin_open` y `tty` | Mantienen disponible una terminal para el proceso Bash inicial. |
| `DISPLAY` | Indica a qué pantalla conectarse. |
| `XAUTHORITY` | Indica dónde leer la credencial de la sesión gráfica dentro del contenedor. |
| `QT_X11_NO_MITSHM` | Pide a Qt evitar la extensión de memoria compartida MIT-SHM al mostrar ventanas por X11. |
| `volumes` | Comparte el workspace con escritura y los recursos de conexión gráfica en modo de solo lectura. |

En `/tmp/.X11-unix` están los puntos de conexión locales del servidor gráfico. El archivo `.xauth` aporta la autorización. **Pantalla, autorización y aceleración son tres cosas distintas**. Podés tener una ventana visible con gráficos calculados por la CPU.

Compose exige los cuatro identificadores locales. `make iniciar` y `make relanzar` actualizan automáticamente `HOST_UID`, `HOST_GID`, `VIDEO_GID` y `RENDER_GID` en `.env`. Para preparar otra PC o consultar Compose antes del primer arranque, ejecutá `make configurar`. Esto solo actualiza el archivo local. No distribuyas `.env` con el proyecto.

### ▶️ scripts/iniciar.sh · Preparar el arranque

1. Se posiciona en la carpeta del proyecto y comprueba que el usuario no sea root, que existan Docker y xauth y que haya pantalla.
2. Busca los dispositivos gráficos y obtiene los grupos con `stat`. También consulta los identificadores de tu usuario. Si hay varias GPU, usa el primer renderD y busca su tarjeta mediante sysfs. Si no encuentra una coincidencia, usa la primera tarjeta disponible.
3. Crea `ros2_ws/src` si falta. Si ya existe, conserva su contenido.
4. Lee la autorización de la pantalla con `xauth`, adapta el registro para que pueda usarse desde el contenedor y escribe `.xauth` con permisos `600`. Mantiene el mismo archivo para que un montaje activo vea la actualización.
5. Valida Compose con `config -q`. Después ejecuta `up -d --build`. La opción `-d` deja el servicio en segundo plano y `--build` solicita construir la imagen. Docker puede reutilizar capas que ya tenga guardadas.
6. Comprueba desde dentro los GID, la presencia de los dispositivos y el acceso de lectura y escritura al dispositivo de renderizado. Si falla esta última comprobación, el servicio puede haber quedado iniciado. Consultá `make estado`.

### 🩺 scripts/gpu.sh · Comprobar el resultado

Busca el contenedor activo del servicio, consulta su configuración real con `docker inspect` y ejecuta `id`, `ls` y `glxinfo -B` dentro. Devuelve un error si identifica renderizado por software, indirecto o si no puede reconocer la línea del renderizador. `make gpu` sirve para diagnosticar, no para modificar la configuración.

### 📁 Archivos ocultos

- `.dockerignore` limita los archivos que se envían al proceso de construcción. Solo deja pasar el Dockerfile.
- `.gitignore` evita agregar por defecto a Git el archivo de autorización, el entorno local y el contenido de ros2_ws salvo las fuentes de src y los programas y guías publicados en `practicas/01` y `practicas/02`. El montaje sigue siendo de lectura y escritura. Las variantes personales y los resultados quedan locales. Hacé una copia independiente para conservarlos.
- `.xauth` se genera en tu PC. Es una credencial privada. No la adjuntes en consultas ni la publiques.

Consultá [los comandos de Make](ayuda.txt) o ejecutá `make help` desde la raíz.

## 7. 🧯 Resolución de problemas

Leé primero las líneas anteriores a `make: *** ... Error 1` o `Error 2`. La última línea indica qué tarea terminó mal. El detalle suele estar más arriba.

| Síntoma | Qué hacer |
|---|---|
| `No rule to make target` o falta el Makefile | 🖥️ Ejecutá `pwd` y `ls`. Entrá a la carpeta que contiene el Makefile actualizado. |
| `Cannot connect to the Docker daemon` | 🖥️ Probá `docker ps`. En Ubuntu con Docker Engine como servicio, consultá `systemctl status docker`. |
| `permission denied` al ejecutar `docker ps` | 🖥️ Revisá los permisos de tu usuario para Docker. El script rechaza `sudo make iniciar`. |
| `Falta DISPLAY` o no se encontró la cookie | 🖥️ Abrí una terminal desde la sesión gráfica del usuario. Comprobá `echo "$DISPLAY"` y `command -v xauth`. Volvé a ejecutar `make iniciar`. |
| `.xauth es un directorio` | 🖥️ Revisá `ls -ld .xauth`. Si es una carpeta creada por error, renombrala con `mv .xauth .xauth.anterior` y usá `make relanzar`. |
| `Devices=null` y `Groups=null` | 🖥️ El contenedor inspeccionado se creó sin esas opciones. Seguí el diagnóstico de abajo. |
| `Failed to query drm device`, `failed to create dri3 screen` o `failed to load driver: iris` | 🖥️ Usá `make gpu`. Comprobá dispositivos, GID y renderizador. El mensaje aislado no identifica una causa única. |
| `XDG_RUNTIME_DIR not set` | 🐳 Revisá `echo "$XDG_RUNTIME_DIR"` y `ls -ld /home/ubuntu/.runtime`. Si falta la configuración, verificá que reconstruiste la imagen actual. |
| `ros2: command not found` | 🖥️ Usá `make aula`. 🐳 Dentro, probá `source /opt/ros/humble/setup.bash` y `ros2 --help`. |
| La tortuga aparece pero no se mueve | Verificá que `make mando` siga abierto y que la terminal del mando tenga el foco. Observá `/turtle1/cmd_vel` desde otra aula. |
| Hay dos tortugas en ventanas distintas | Cerrá las instancias repetidas y lanzá una sola. Usar `&` deja un proceso en segundo plano. Las tareas de esta guía no lo necesitan. |

### Caso concreto · Docker no muestra los dispositivos

🖥️ **PC**, en el proyecto:

```bash
ls -l /dev/dri/
docker compose -f compose.yaml config
docker compose -f compose.yaml ps -a
```

La primera orden verifica el hardware del host. La segunda muestra la configuración que Compose interpreta en esa terminal. La tercera identifica los contenedores de este proyecto. Si aparecen dispositivos en la PC pero faltan en Compose, comprobá que abriste la carpeta y el archivo correctos. Si están configurados pero el contenedor activo no los recibió, guardá el trabajo y ejecutá:

```bash
make relanzar
make gpu
```

Compará la configuración con los grupos del contenedor activo. Las variables exportadas en la terminal tienen prioridad sobre `.env`. Si cambian los grupos, ejecutá `make iniciar` para aplicar la configuración.

### Prueba temporal · Dibujar por CPU

Si el contenedor ya arranca y la pantalla está autorizada, cerrá la tortuga anterior. Entrá con `make aula` y ejecutá dentro:

```bash
LIBGL_ALWAYS_SOFTWARE=true ros2 run turtlesim turtlesim_node
```

La variable se aplica solo a esa ejecución. Si la ventana funciona así, podés seguir practicando mientras investigás la aceleración. La prueba no repara el acceso a la GPU ni resuelve una autorización X11 ausente.

## 8. 📚 Para seguir aprendiendo

- [Tutoriales de ROS 2 Humble](https://docs.ros.org/en/humble/Tutorials.html)
- [Práctica de TurtleSim y teleoperación](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html)
- [Tópicos de ROS 2](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Topics/Understanding-ROS2-Topics.html)
- [Conceptos de Docker](https://docs.docker.com/get-started/docker-concepts/)
- [Variables de entorno de Mesa](https://docs.mesa3d.org/envvars.html)

<a id="consola"></a>

## Alternativa sin pantalla ni GPU

En 🖥️ **Host**, desde la raíz, `make consola` inicia el servicio independiente `aula` y abre la primera sesión 🐳. Si venís de la Clase 01, compará ahora los entornos y compilá cuando lo pida la clase. Para volver a entrar o abrir otra función en una nueva terminal del host, desde la misma raíz usá

```bash
docker compose -p curso_consola -f consola.yaml exec aula bash
```

Para compilar una vez, dentro del contenedor ejecutá

```bash
cd ~/ros2_ws
colcon build --symlink-install --base-paths src
source install/setup.bash
```

El servicio de consola funciona sin red externa. Podés practicar las consultas de texto de las clases 02 a 11 y los controles de 13 y 14. En vez de make sim usá `ros2 run turtlesim turtlesim_node` dentro de la consola. Para el mando ejecutá `ros2 run turtlesim turtle_teleop_key` en otra sesión del mismo servicio y dale foco para usar las flechas. La tortuga funciona sin ventana. Observá los cambios con echo. Para el supervisor usá `python3 /curso/04_supervision/monitor.py` en otra consola del mismo servicio. Omití las herramientas gráficas y evitá compilar en los dos servicios al mismo tiempo.

Para cerrar, salí de las terminales con `exit` y ejecutá en la PC

```bash
docker compose -p curso_consola -f consola.yaml stop aula
```

Sin Docker podés hacer la clase 00, los ejercicios de instrumentación y `make pruebas`.

Para probar las figuras en esa consola, ejecutá `python3 -B /curso/05_integrador/test_grafica.py`. Para regenerar las curvas de referencia seguí los ensayos de [13](clases/13.md) y [14](clases/14.md) con la implementación de referencia. Revisá comparacion.png y el PNG del CSV nominal antes de reemplazar respectivamente docs/figuras/eje.png y docs/figuras/recorrido.png. Los tiempos medidos pueden variar.

## Mantenimiento del manual

Para regenerar docs/Curso-ROS2.html a partir de Markdown, desde la raíz de la PC usá un entorno virtual de Python.

```bash
python3 -m venv .venv
.venv/bin/pip install Markdown==3.5.2
.venv/bin/python scripts/manual.py
.venv/bin/python scripts/test_manual.py
```

Para regenerar los 30 SVG de la clase 00, desde la raíz usá el mismo entorno virtual con Matplotlib y NumPy. La edición actual se generó con Matplotlib 3.6.3. Los dibujos y curvas se calculan localmente. Para leer el manual conservá la carpeta figuras junto al HTML.

```bash
.venv/bin/pip install matplotlib numpy
.venv/bin/python scripts/figuras00.py
.venv/bin/python scripts/manual.py
```

## Regenerar la guía rápida en el host

Para consultar los documentos alcanza con el navegador y un lector de PDF. Para editarlos, usá Python 3 con Markdown y Pycairo, Make y las fuentes DejaVu Sans y Mono (en Ubuntu, `python3-markdown`, `python3-cairo`, `make` y `fonts-dejavu-core`). Desde la raíz ejecutá `make cheatsheet`. Si usás otro intérprete, indicá `make cheatsheet PYTHON=.venv/bin/python`.

Editá [la fuente Markdown](CHEATSHEET.md). El generador selecciona filas y ejemplos para las cuatro páginas A4, dibuja el árbol a partir de la tabla de diagnóstico y actualiza el manual. Si cambiás el orden de las filas, revisá también la selección en `scripts/cheatsheet.py`. No hace falta iniciar Docker.
