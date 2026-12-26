# 🐢 Primeros pasos con ROS 2 Humble y Docker

**[Empezá por la clase 1](docs/CURSO.md)** · [Curso en HTML](docs/Curso-ROS2.html) · [Python con TurtleSim](curso/01_turtlesim/README.md) · [Prácticas](curso/README.md) · [Comandos](docs/ayuda.txt)

ROS 2 conecta programas llamados nodos. En las clases 1 y 2 vas a comparar los tópicos de infraestructura con los que agrega TurtleSim. Después vas a construir en Python la misma orden que genera el teclado.

En esta práctica vas a abrir una ventana con una tortuga, moverla con las flechas y ver los mensajes que viajan entre el teclado y el simulador. Todo ocurre en tu PC. No necesitás un robot físico.

**¿Qué vas a comprobar?** Que el entorno arranca, que la ventana se puede dibujar, que dos programas se comunican y que los archivos de trabajo quedan guardados. Cada prueba verifica algo diferente. Por ejemplo, ver la tortuga no alcanza para confirmar que la GPU está acelerando los gráficos.

## 🧭 Cómo leer esta guía

Si ya tenés Docker y el proyecto funcionando, abrí la clase 1 antes de iniciar la tortuga. Para instalar el entorno, seguí las secciones 1 a 4 y retomá el curso.

- 🖥️ **PC o host** indica una terminal de tu Linux habitual. Acá se ejecutan los comandos `make` y `docker`.
- 🐳 **Contenedor** indica una terminal abierta con `make aula`. Acá vas a ejecutar los comandos `ros2`.
- ✅ **Resultado esperado** indica qué deberías observar.
- ⚠️ **Atención** indica una precaución o una situación en la que conviene detenerse.

En los ejemplos, copiá solamente los comandos. Ejecutalos de a uno y revisá el resultado. Una línea que empieza con `#` dentro de un bloque de Bash es un comentario.

| Si la terminal muestra algo parecido a… | Estás en… |
|---|---|
| `raxt@itba:~/robots_workspace/Containers/Curso-ROS2$` | 🖥️ La PC del ejemplo |
| `ubuntu@itba:~$` | 🐳 El contenedor del ejemplo |

El nombre de la máquina puede coincidir en ambos. Si dudás, ejecutá `whoami` y `pwd`. El primero muestra tu usuario y el segundo, la carpeta actual. En el contenedor de este proyecto se esperan `ubuntu` y, al entrar, `/home/ubuntu`.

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

Esta versión está pensada para **Linux con escritorio gráfico, Docker Engine local, Compose v2 y dispositivos gráficos en `/dev/dri`**. El caso de referencia es Ubuntu con gráfica Intel. Usá una terminal de la sesión gráfica local, sin anteponer `sudo` a `make`.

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
sudo apt install make xauth unzip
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

En la PC `itba` se observaron estos valores:

| Dispositivo | Grupo | GID | Para qué sirve |
|---|---|---:|---|
| `/dev/dri/card1` | `video` | 44 | Interfaz primaria del dispositivo gráfico. |
| `/dev/dri/renderD128` | `render` | 110 | Permite solicitar operaciones de renderizado a la GPU. |

El **GID** es el número con el que Linux identifica a un grupo. El nombre y el número pueden variar en otras computadoras. El script consulta los propietarios de los archivos para obtener los números reales. Si hay varias GPU, toma el primer archivo de cada tipo y ambos podrían corresponder a tarjetas diferentes.

⚠️ Si `DISPLAY` está vacío o falta alguno de los dos tipos de dispositivo, revisá la sección 10. El inicio de este proyecto exige esos recursos incluso si después querés probar el renderizado por CPU.

## 3. 📦 Instalar o actualizar el proyecto

### Si es tu primera instalación

🖥️ **PC** · Suponiendo que el archivo está en `~/Descargas`:

```bash
mkdir -p ~/robots_workspace/Containers
cd ~/robots_workspace/Containers
unzip ~/Descargas/Curso-ROS2.zip
cd Curso-ROS2
ls -la
```

`~` representa tu carpeta personal. `mkdir -p` crea los directorios que falten. `cd` cambia de carpeta. `unzip` extrae el ZIP y `ls -la` lista su contenido, incluidos los archivos ocultos. Si tu navegador usa `Downloads`, ajustá la ruta.

✅ Tenés que ver `Makefile`, `Dockerfile`, `compose.yaml`, `scripts/iniciar.sh`, `scripts/gpu.sh` y `README.md`. A partir de acá, los comandos `make` se ejecutan en esta carpeta.

### Si ya tenés el proyecto

Si solo querés actualizar la documentación, reemplazá únicamente `README.md`. **No hace falta recrear el contenedor para leer esta guía.**

Para actualizar también los scripts, respaldá primero tus archivos modificados y copiá a `ros2_ws` cualquier trabajo que tengas dentro del contenedor. Desde la carpeta `Containers`, `unzip -o ~/Descargas/Curso-ROS2.zip` sobrescribe los archivos del proyecto que coincidan. Respaldá también `ros2_ws/src` porque se distribuyen las fuentes. Usá la misma carpeta que antes para conservar la ruta del trabajo y la identidad del proyecto en Compose. El antiguo `compose.gpu.yaml` ya no se utiliza.

## 4. 🚀 Primer arranque y prueba gráfica

🖥️ **PC** · Para una instalación nueva:

```bash
make iniciar
```

Si venís de una versión anterior y querés aplicar cambios de dispositivos o permisos, usá `make relanzar` en lugar de `make iniciar`. **Relanzar reemplaza el contenedor**. Leé la sección 7 si guardaste archivos fuera del workspace.

La primera construcción descarga la imagen base e instala los paquetes. Necesita Internet y puede demorar varios minutos. En construcciones posteriores Docker puede reutilizar pasos anteriores. Cuando vuelva el indicador de la terminal, ejecutá:

```bash
make estado
make gpu
```

✅ En el estado buscá el servicio `humble` en ejecución. En el diagnóstico, leé estos datos por separado:

| Dato | Qué comprueba |
|---|---|
| `Devices` incluye `/dev/dri` | Docker recibió la configuración de dispositivos. |
| `Groups` incluye `44` y `110` en itba | Docker recibió los grupos adicionales. El orden no importa. |
| `id` y `ls -l /dev/dri` | El usuario dentro del contenedor tiene los grupos y puede ver los dispositivos. Pueden aparecer números en vez de nombres. |
| `OpenGL renderer string` | Identifica quién dibuja. En itba se espera una referencia a Intel. `llvmpipe` o `softpipe` indican uso de CPU. |

`glxinfo -B` consulta la implementación gráfica OpenGL de la sesión. Un resultado `direct rendering: Yes` por sí solo no acredita aceleración por hardware. Verificá también el nombre del renderizador. El diagnóstico detecta varios casos de software conocidos, pero no certifica el rendimiento de todas las aplicaciones.

## 5. 🐢 Primera práctica con tres terminales

Abrí tres pestañas con `Ctrl + Shift + T` o tres ventanas. Cada una permite dejar un programa corriendo mientras trabajás en otra. **Las tres usan el mismo contenedor.**

### A · Abrir el simulador

🖥️ **PC, terminal A**

```bash
cd ~/robots_workspace/Containers/Curso-ROS2
make sim
```

✅ Aparece una ventana con una tortuga cerca del centro. La terminal queda ocupada porque el programa está funcionando. Dejala abierta. Si ya tenías una tortuga de un intento anterior, cerrala antes de iniciar otra.

### B · Manejar la tortuga

🖥️ **PC, terminal B**

```bash
cd ~/robots_workspace/Containers/Curso-ROS2
make mando
```

Hacé clic **dentro de la terminal B** y pulsá ↑. Después probá ← y nuevamente ↑. La tortuga debería avanzar, girar y avanzar en la nueva dirección. Las flechas ↓ y → permiten retroceder y girar hacia el otro lado.

### C · Observar los mensajes

🖥️ **PC, terminal C**

```bash
cd ~/robots_workspace/Containers/Curso-ROS2
make aula
```

🐳 **Contenedor, en la misma terminal C**

```bash
ros2 node list
ros2 topic list
ros2 topic echo /turtle1/pose --once
```

✅ La primera orden lista participantes, la segunda muestra canales de comunicación y la tercera espera un único mensaje de posición. Una salida posible al inicio es:

```text
x: 5.544445
y: 5.544445
theta: 0.0
linear_velocity: 0.0
angular_velocity: 0.0
```

`x` e `y` indican la ubicación en el plano. `theta` es la orientación en radianes. Las dos velocidades indican cuánto avanza y cuánto gira. Si ya la moviste, los números van a ser distintos.

🐳 **Contenedor, terminal C**

```bash
ros2 topic echo /turtle1/cmd_vel
```

Volvé a la terminal B y tocá ↑. Mirá `linear.x` en la terminal C. Después pulsá ← y observá `angular.z`. Si no presionás una tecla, el observador puede quedar esperando un mensaje. Para terminar la observación, volvé a C y pulsá `Ctrl + C`.

**Experimento:** ejecutá `ros2 topic echo /turtle1/pose` en C y repetí la secuencia en B. Al avanzar cambia la posición. Al girar sobre el lugar cambia principalmente la orientación. Comparaste lo que se pidió con lo que el simulador hizo.

## 6. 📡 Qué acabás de hacer con ROS 2

Un **nodo** es un participante que realiza una tarea. Un **tópico** es un canal con nombre por el que circulan mensajes de un tipo definido. Un **publicador** envía mensajes y un **suscriptor** los recibe. Un mismo nodo puede cumplir ambos roles.

| Tópico | Quién publica | Contenido |
|---|---|---|
| `/turtle1/cmd_vel` | Control por teclado | Orden de velocidad lineal y angular, de tipo `geometry_msgs/msg/Twist`. |
| `/turtle1/pose` | Simulador | Posición, orientación y velocidades simuladas, de tipo `turtlesim/msg/Pose`. |
| `/turtle1/color_sensor` | Simulador | Color detectado bajo la tortuga, de tipo `turtlesim/msg/Color`. |

El teclado publica una orden. El simulador está suscripto a ese canal, calcula el movimiento y publica el estado resultante. `ros2 topic echo` agrega un suscriptor para observar los mensajes. En esta práctica no necesitás configurar un broker MQTT.

🐳 **Contenedor** · Para inspeccionar la conexión mientras A y B siguen activos:

```bash
ros2 topic info /turtle1/cmd_vel -v
ros2 interface show geometry_msgs/msg/Twist
ros2 topic hz /turtle1/pose
```

La primera orden identifica publicadores y suscriptores. La segunda muestra los campos del mensaje. La tercera estima cuántos mensajes de posición recibe por segundo. Detenela con `Ctrl + C`.

### 🛑 Cerrar la práctica

1. En B, pulsá `Ctrl + C` para detener el teclado.
2. En A, cerrá la ventana de TurtleSim o pulsá `Ctrl + C` en su terminal.
3. En C, interrumpí cualquier observación con `Ctrl + C` y escribí `exit` para volver a la PC. Salir de esa terminal deja el contenedor funcionando.
4. En la PC, ejecutá `make detener` y después `make estado`. Para volver otro día, usá `make iniciar` y repetí la sección 5.

## 7. 💾 Qué queda guardado

Hay dos rutas que apuntan a la misma carpeta. Docker llama a esta conexión *bind mount*.

| 🖥️ Ruta en la PC, desde el proyecto | 🐳 Ruta en el contenedor |
|---|---|
| `./ros2_ws` | `/home/ubuntu/ros2_ws` |
| `./curso` | `~/curso` → `/curso` (solo lectura) |
| `./ros2_ws/src` | `/home/ubuntu/ros2_ws/src` |

Para comprobarlo, iniciá el servicio y entrá con `make aula`. En el contenedor ejecutá:

```bash
cd ~/ros2_ws/src
printf 'Mi primera prueba de ROS 2\n' >> prueba-ros2.txt
exit
```

🖥️ **PC** · Desde la carpeta del proyecto:

```bash
cat ros2_ws/src/prueba-ros2.txt
```

✅ Vas a leer la línea que escribiste dentro del contenedor. `>>` agrega una línea al final del archivo. El archivo sigue en tu PC incluso si se reemplaza el contenedor.

| Qué modificás | Tras detener y arrancar el mismo contenedor | Tras recrearlo |
|---|---|---|
| Código dentro de `ros2_ws` | Se conserva | Se conserva si usás la misma carpeta del host |
| Archivos creados en `/home/ubuntu` fuera de la carpeta compartida | Se conservan | Se pierden los cambios manuales |
| Paquetes instalados a mano dentro del contenedor | Se conservan | Se pierden los cambios manuales |
| Paquetes declarados en el Dockerfile | Disponibles | Disponibles al construir correctamente la imagen |
| Programas en ejecución y posición de la tortuga | Se interrumpen | Se reinician al lanzar la práctica de nuevo |

**Para incorporar una herramienta en forma permanente**, agregá el nombre del paquete a la lista de `apt-get install` en el Dockerfile, guardá el archivo y ejecutá `make relanzar`. Para el código propio, usá `ros2_ws/src` y hacé copias de seguridad. El `.gitignore` de este proyecto excluye todo `ros2_ws/`, de modo que subir la configuración a Git no respalda tus programas.

## 8. 🔎 Cómo funciona cada archivo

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
- `.gitignore` evita agregar por defecto a Git el archivo de autorización, el entorno local y el contenido de ros2_ws salvo las fuentes de src.
- `.xauth` se genera en tu PC. Es una credencial privada. No la adjuntes en consultas ni la publiques.

## 9. 🎛️ Referencia del Makefile

Para el curso, usá `make iniciar`, `make diagnostico` y `make aula`. Abrí [Índice de prácticas](curso/README.md) para empezar. Las prácticas también están en `~/curso/01_turtlesim` dentro del aula.

| En la PC | Resultado |
|---|---|
| `make build` | Compila el workspace. Abrí otra aula para cargar el resultado automáticamente o ejecutá `source ~/ros2_ws/install/setup.bash` en la actual. |
| `make nodos` y `make topicos` | Consultan el dominio local 25. |
| `make grafico` | Abre el grafo de conexiones en rqt_graph. |
| `make sim` y `make mando` | Ejecutan el simulador y el teclado en terminales separadas. |
| `make monitor` | Publica el estado de la telemetría. |
| `make integrador` | Controla la tortuga por posición y registra un CSV. Cerrá el mando antes. |
| `make pruebas` | Verifica la lógica del supervisor sin Docker. |


Todas las tareas se ejecutan en la PC, desde la carpeta que contiene el Makefile.
 
Ejecutá `make help` para ver la guía paso a paso de configuración, simulación, programación y diagnóstico. Para recorrerla por pantalla, usá `make help | less`.

| Comando | Cuándo usarlo | Qué ejecuta |
|---|---|---|
| `make iniciar` | Primer arranque o nueva sesión | Prepara el entorno, construye e inicia. Compose puede recrear el servicio si cambió la imagen o la configuración. |
| `make relanzar` | Aplicar cambios y forzar el reemplazo | Agrega `--force-recreate`. Puede reutilizar la caché de construcción. |
| `make estado` | Saber si el servicio está activo | Consulta `docker compose ps`. Si no hay filas, probá `docker compose ps -a` para incluir los detenidos. |
| `make aula` | Practicar en el dominio local 25 | Abre Bash en el directorio personal. Usá `ls ~/curso` para ver los ejemplos y `cd ~/ros2_ws` para trabajar. |
| `make entrar` | Trabajar con ROS 2 | Abre una terminal Bash como `ubuntu` dentro del contenedor activo. |
| `make gpu` | Comprobar los gráficos | Ejecuta `scripts/gpu.sh`. |
| `make tortuga` | Abrir la ventana | Ejecuta `ros2 run turtlesim turtlesim_node`. |
| `make teclado` | Mover la tortuga | Ejecuta `ros2 run turtlesim turtle_teleop_key`. |
| `make detener` | Finalizar la sesión | Detiene el servicio sin borrar el contenedor. |

¿Querés ver qué orden se ejecutaría sin lanzarla? Probá `make -n relanzar`. Muestra la llamada al script. Para leer las órdenes internas, abrí `scripts/iniciar.sh` con un editor.

## 10. 🧯 Resolución de problemas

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
| La tortuga aparece pero no se mueve | Verificá que `make mando` siga abierto y que la terminal B tenga el foco. Observá `/turtle1/cmd_vel` desde C. |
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

## 11. 📚 Para seguir aprendiendo

- [Tutoriales de ROS 2 Humble](https://docs.ros.org/en/humble/Tutorials.html)
- [Práctica de TurtleSim y teleoperación](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html)
- [Tópicos de ROS 2](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Topics/Understanding-ROS2-Topics.html)
- [Conceptos de Docker](https://docs.docker.com/get-started/docker-concepts/)
- [Variables de entorno de Mesa](https://docs.mesa3d.org/envvars.html)

**Próximo ejercicio:** antes de tocar el teclado, intentá predecir qué campos de `cmd_vel` y `pose` van a cambiar al retroceder y al girar. Después medilos. Esa diferencia entre una orden y el estado observado también es central al trabajar con un robot físico.

