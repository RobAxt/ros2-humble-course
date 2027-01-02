# ROS 2 Humble — Cheat Sheet

**Guía rápida de comandos y diagnóstico** · [Imprimir en cuatro páginas A4](CHEATSHEET.pdf) · [Volver al curso](CURSO.md)

**Para volver al laboratorio en menos de un minuto**, si el escritorio ya está preparado, mirá `make estado` en la raíz del proyecto. Si `humble` está `Up`, seguí con `make nodos` y `make aula`. Si está detenido, usá `make iniciar`. Una construcción o descarga puede tardar más.

| Busco… | Ir directamente a… |
|---|---|
| Abrir el aula | [Inicio](#cs-inicio) · [Entorno](#cs-entorno) · [Cargar ROS](#cs-source) · [Paquetes](#cs-paquetes) |
| Encontrar un programa | [Nodos](#cs-nodos) · [Daemon](#cs-daemon) · [Tópicos](#cs-topicos) · [Grafo](#cs-grafico) |
| Inspeccionar datos | [Escuchar](#cs-echo) · [Tipos](#cs-tipos) · [Medir](#cs-medir) · [QoS](#cs-qos) |
| Experimentar | [Publicar](#cs-publicar) · [TurtleSim](#cs-tortuga) · [Servicios](#cs-servicios) · [Grabar y reproducir](#cs-bag) |
| Programar | [Compilar](#cs-build) · [Python](#cs-python) · [Linux](#cs-linux) · [Prácticas](#cs-practicas) |
| Resolver una falla | [Síntomas](#cs-fallas) · [No recibo mensajes](#cs-arbol) |

**Dónde escribir** · 🖥️ **HOST** en la PC desde la raíz del repositorio · 🐳 **CONTENEDOR** en Bash después de `make aula` · 🐍 **PYTHON** en un programa o intérprete.

**Qué hace** · 🔍 **CONSULTA** inspecciona (algunas herramientas crean lectores) · ⚠️ **ATENCIÓN** cambia el estado · 🧪 **AVANZADO** ampliación opcional. Cada fila es una alternativa. Los comandos que esperan mensajes se interrumpen con Ctrl+C en su propia terminal.

<a id="cs-inicio"></a>

## 01 · Quiero abrir el laboratorio

🖥️ **HOST** · [Preparación inicial](clases/01.md) · [Instalación y consola sin pantalla](entorno.md)

| Tarea | Comando | Qué mirar |
|---|---|---|
| Estado | `make estado` | Fila `humble` y estado `Up`. Requiere configuración local. |
| ⚠️ Iniciar | `make iniciar` | Prepara pantalla, construye la imagen y levanta el servicio. |
| Diagnóstico | `make diagnostico` | Buscá cero fallos. Si está detenido, no completa las pruebas internas. |
| GPU | `make gpu` | Dispositivos, grupos y renderizador OpenGL del servicio activo. |
| Nodos del aula | `make nodos` | Si hay nodos ajenos, suspendé la práctica. |
| Tópicos y tipos | `make topicos` | Canales del dominio del aula. |
| Entrar | `make aula` | Abre otra sesión Bash en el contenedor activo. |
| Simulador | `make sim` | Ventana de TurtleSim. Dejá la terminal ocupada. |
| Mando de TurtleSim | `make mando` | Pulsá flechas con foco en esta terminal. |
| Grafo | `make grafico` | Abre rqt_graph. Refrescá tras un cambio. |
| Pruebas sin ROS | `make pruebas` | Python puro en la PC, incluso sin Docker. |
| ⚠️ Detener | `make detener` | Interrumpe el servicio y sus procesos. Coordiná antes. |
| ⚠️ Recrear | `make relanzar` | Fuerza el reemplazo. Respaldá primero lo que esté fuera de los montajes. |

> ⚠️ **ATENCIÓN** · Iniciar, detener y recrear afectan al servicio. Abrir un aula agrega una sesión. Salir con `exit` cierra esa sesión. Usá simulador, mando y grafo solo en un aula libre.

Con el servicio detenido podés consultar el estado, iniciar, recrear y correr las pruebas. `make diagnostico` puede indicar por qué no está listo. Para GPU, nodos, tópicos, aula, simulador, mando y grafo necesitás el servicio activo.

| Función en TurtleSim | Dónde escribir | Qué ejecutar |
|---|---|---|
| Consultas o lector de pose (A) | Host → Aula | `make aula` |
| Simulador (B) | Host | `make sim` |
| Mando (C) | Host | `make mando` |
| Grafo (D) | Host | `make grafico` |
| Observador de órdenes (E) | Host → Aula | `make aula` |
| Consultas auxiliares si A escucha (F) | Host → Aula | `make aula` |

Abrí cada terminal cuando la necesites. En la primera prueba de la [Clase 02](clases/02.md) B y C entran al aula como emisor y receptor de texto. En escritorio, con `exit` vuelven al host para lanzar simulador y mando. [Sin pantalla](entorno.md#consola), ambas siguen en el aula y el grafo se consulta en las capturas. Los alias `entrar`, `tortuga` y `teclado` pueden heredar otro dominio.

<a id="cs-entorno"></a>

## 02 · ¿Dónde estoy trabajando?

🔍 **HOST y CONTENEDOR** · Repetí en ambos lados. La misma ruta puede apuntar a intérpretes distintos.

| Tarea | Comando | Qué mirar |
|---|---|---|
| Usuario | `whoami` | Dentro del aula se espera `ubuntu`. |
| Directorio actual | `pwd` | La raíz del proyecto en la PC y la carpeta personal al entrar. |
| Archivos y permisos | `ls -la` | Incluye archivos ocultos. |
| Núcleo | `uname -r` | Docker nativo en Linux comparte el kernel. |
| Distribución | `cat /etc/os-release` | La imagen usa Ubuntu 22.04. |
| Intérprete | `which python3` | Ruta que resuelve la terminal. |
| Versión de Python | `python3 --version` | En la imagen, Python 3.10. |
| CLI disponible | `which ros2` | Esperá una ruta bajo `/opt/ros/humble` en el aula. |
| Biblioteca cliente | `python3 -c "import rclpy; print(rclpy.__file__)"` | En la PC puede faltar. Comprobá dentro del aula. |


Variables activas · Revisá antes de compartir la salida.

```bash
env | grep -E '^(ROS|RMW|AMENT)'
```

| Variable | Interpretación en el aula |
|---|---|
| `ROS_DISTRO` | `humble`, distribución cargada. |
| `ROS_DOMAIN_ID` | `25`, grupo de descubrimiento del curso. No ofrece aislamiento de seguridad. |
| `ROS_LOCALHOST_ONLY` | `1` limita la comunicación de ROS al equipo local. |
| `ROS_VERSION` | `2`, generación de ROS. |
| `ROS_PYTHON_VERSION` | `3`, versión mayor de Python. |
| `AMENT_PREFIX_PATH` | Prefijos de instalación donde se buscan paquetes, separados por dos puntos. |
| `RMW_IMPLEMENTATION` | Implementación de comunicación elegida explícitamente. Puede faltar y usarse la predeterminada. |

Las variables pueden estar ausentes si no cargaste el entorno o si se aplican valores predeterminados. Una variable correcta no demuestra tráfico.

| Ruta en el contenedor | Contenido y persistencia |
|---|---|
| `/opt/ros/humble` | Base instalada en la imagen. Los cambios internos fuera de montajes pueden perderse al recrear. |
| `/curso` | Material de `./curso` en la PC, montado en **solo lectura**. |
| `~/ros2_ws` | `./ros2_ws` en la PC, montado con **lectura y escritura** según permisos. |
| `~/ros2_ws/src` | Fuentes de los paquetes. |
| `~/ros2_ws/build` | Construcción intermedia. |
| `~/ros2_ws/install` | Instalación del workspace, incluidos los scripts de entorno. |
| `~/ros2_ws/log` | Registros de compilación. |
| `~/ros2_ws/practicas` | Referencias por clase y copias personales. Compartir una carpeta no crea un respaldo. |

<a id="cs-source"></a>

## 03 · Quiero cargar ROS en esta terminal

🐳 **CONTENEDOR** · `make aula` pasa dominio 25 y alcance local. Bash lee `~/.bashrc`, carga la base y suma el entorno local si existe. `source` aplica ajustes en **esta** sesión. Una terminal abierta antes de compilar no se actualiza sola.

| Tarea | Comando | Interpretación |
|---|---|---|
| Base o underlay | `source /opt/ros/humble/setup.bash` | Carga la instalación de Humble. |
| Sumar el overlay | `source ~/ros2_ws/install/local_setup.bash` | Agrega el proyecto a una base ya cargada. |
| Cargar la cadena | `source ~/ros2_ws/install/setup.bash` | Alternativa que carga también los entornos padre registrados al compilar. |
| Distribución | `echo "$ROS_DISTRO"` | `humble` |
| Dominio | `echo "$ROS_DOMAIN_ID"` | `25` |
| Alcance | `echo "$ROS_LOCALHOST_ONLY"` | `1` |
| Prefijos | `echo "$AMENT_PREFIX_PATH"` | Buscá el proyecto y la base. |

Si falta `install`, primero [compilá](#cs-build). Cargar la base por sí sola no establece las dos opciones del aula.

<a id="cs-paquetes"></a>

## 04 · ¿Dónde está el programa?

🐳 **CONTENEDOR · CONSULTA**

| Tarea | Comando | Qué mirar |
|---|---|---|
| Paquetes visibles | `ros2 pkg list` | Instalaciones localizables desde esta sesión. |
| Localizar TurtleSim | `ros2 pkg prefix turtlesim` | Base de Humble. |
| Localizar emisor | `ros2 pkg prefix demo_nodes_cpp` | Paquete de demostración C++. |
| Localizar lector | `ros2 pkg prefix demo_nodes_py` | Paquete de demostración Python. |
| Localizar proyecto | `ros2 pkg prefix avances` | Tras compilar y cargar, termina en `install/avances`. |
| Ejecutables | `ros2 pkg executables turtlesim` | Simulador y teclado, entre otros. |
| Demos instaladas | `ros2 pkg executables demo_nodes_cpp` | Buscá `talker`. |
| Manifiesto | `ros2 pkg xml turtlesim` | Versión y dependencias declaradas. |

Para encontrar `turtlesim` entre los paquetes instalados, filtrá por nombre.

```bash
ros2 pkg list | grep turtle
```

El **paquete** distribuye recursos. Un **ejecutable** es el programa que arrancás. Un **nodo** participa en ejecución. El **tópico** nombra el canal. La **interfaz** fija la estructura que se intercambia.

| Paquete | Ejecutable | Nodo habitual | Tópico | Interfaz |
|---|---|---|---|---|
| demo_nodes_cpp | talker | /talker | /chatter | std_msgs/msg/String |
| demo_nodes_py | listener | /listener | /chatter | std_msgs/msg/String |
| turtlesim | turtlesim_node | /turtlesim | /turtle1/pose | turtlesim/msg/Pose |
| turtlesim | turtle_teleop_key | /teleop_turtle | /turtle1/cmd_vel | geometry_msgs/msg/Twist |

<a id="cs-nodos"></a>

## 05 · ¿Qué nodos están ejecutándose?

🐳 **CONTENEDOR · CONSULTA** · Probá cada nombre mientras corre el programa correspondiente.

| Tarea | Comando | Qué mirar |
|---|---|---|
| Nodos visibles | `ros2 node list` | Participantes descubiertos. |
| Incluir ocultos | `ros2 node list --all` | Incluye nombres con guion bajo inicial. |
| Descubrir sin caché | `ros2 node list --no-daemon` | Consulta directa. Dale tiempo al descubrimiento. |
| Simulador | `ros2 node info /turtlesim` | Publica pose y recibe órdenes. |
| Teclado | `ros2 node info /teleop_turtle` | Publica en `/turtle1/cmd_vel`. |
| Mi lector | `ros2 node info /lector_pose` | Suscripción a `/turtle1/pose`. |

`node info` muestra publicaciones, suscripciones y extremos de servicios y acciones. `/_ros2cli_3835` puede ser una consulta temporal, `/_ros2cli_daemon_25_...` el auxiliar y `/rqt_gui_py_node_...` la herramienta gráfica. Los sufijos varían.

<a id="cs-daemon"></a>

## 06 · Quiero comprobar el auxiliar de la CLI

🐳 **CONTENEDOR** · El daemon conserva información del grafo. El descubrimiento es distribuido y los datos entre nodos circulan sin pasar por un broker central de la CLI. Una consulta posterior puede volver a iniciarlo.

| Tarea | Comando | Resultado |
|---|---|---|
| Consultar auxiliar | `ros2 daemon status` | Informa si está activo. |
| ⚠️ Iniciar auxiliar | `ros2 daemon start` | Lo deja disponible para consultas. |
| ⚠️ Detener auxiliar | `ros2 daemon stop` | En un aula exclusiva, permite contrastar con `--no-daemon`. |

⚠️ **ATENCIÓN** · Si intervenís en el auxiliar, coordiná con quien use el mismo entorno y restaurá el estado anterior.

<a id="cs-topicos"></a>

## 07 · ¿Quién publica esta orden y quién la recibe?

🐳 **CONTENEDOR · CONSULTA** · Si querés averiguar quién mueve la tortuga, empezá por la fila **Origen de la orden**.

| Tarea | Comando | Qué mirar |
|---|---|---|
| Canales | `ros2 topic list` | Nombres descubiertos. |
| Canales y tipos | `ros2 topic list -t` | Tipo entre corchetes. |
| Incluir ocultos | `ros2 topic list --include-hidden-topics` | Incluye, por ejemplo, canales de acciones. |
| Tipo de la pose | `ros2 topic type /turtle1/pose` | `turtlesim/msg/Pose` |
| Contar extremos | `ros2 topic info /turtle1/pose` | Publisher count y Subscription count. |
| Detalle de pose | `ros2 topic info /turtle1/pose -v` | Identificá al simulador y tus lectores. |
| Origen de la orden | `ros2 topic info /turtle1/cmd_vel -v` | Buscá PUBLISHER y SUBSCRIPTION. |
| Registros | `ros2 topic info /rosout -v` | Publicadores de logs y sus perfiles. |

En `-v`, combiná **Node namespace** (prefijo) y **Node name** (nombre). Cada **endpoint** es un extremo de publicación o suscripción. Su **GID** identifica ese extremo y su **QoS profile** indica qué ofrece o pide.

| Publicadores | Suscriptores | Interpretación tras el descubrimiento |
|---:|---:|---|
| 1 | 1 | Ambos extremos existen. Falta comprobar compatibilidad y tráfico. |
| 1 | 0 | Hay publicador sin lectores descubiertos. |
| 0 | 1 | Un suscriptor espera. |
| 0 | 0 | El nombre termina desapareciendo al actualizar el grafo. |

<a id="cs-echo"></a>

## 08 · Quiero ver los datos que circulan

🐳 **CONTENEDOR** · **Ejecutar `echo` crea un suscriptor y modifica el grafo observado.** `--once` espera una muestra y termina. Sin datos puede quedar esperando.

| Busco | Comando | Resultado |
|---|---|---|
| Texto | `ros2 topic echo /chatter` | Campo `data` de la demo. |
| Pose continua | `ros2 topic echo /turtle1/pose` | También se repite en reposo. |
| Una medición | `ros2 topic echo /turtle1/pose --once` | Una pose. |
| Solo x | `ros2 topic echo /turtle1/pose --field x` | Coordenada horizontal. |
| Solo rumbo | `ros2 topic echo /turtle1/pose --field theta` | Radianes. |
| Órdenes | `ros2 topic echo /turtle1/cmd_vel` | Velocidades solicitadas. |
| Color puntual | `ros2 topic echo /turtle1/color_sensor --once` | RGB de la capa de trazos. |
| Logs | `ros2 topic echo /rosout` | Nivel, marca, nombre y texto. |
| Nombre del emisor | `ros2 topic echo /rosout --field name` | Nodo que escribió el registro. |
| Cambios de parámetros | `ros2 topic echo /parameter_events` | Espera eventos. |
| Lector antes del emisor | `ros2 topic echo /turtle1/pose turtlesim/msg/Pose` | Crea la suscripción aunque aún no haya publicador. |

Si aparece `Could not determine the type for the passed topic`, la CLI no pudo inferir el tipo. Revisá la ortografía y el dominio. Si conocés la interfaz instalada, usá el último comando y después abrí el simulador.

<a id="cs-tipos"></a>

## 09 · ¿Qué estructura tiene el mensaje?

🐳 **CONTENEDOR · CONSULTA**

| Tarea | Comando | Qué mirar |
|---|---|---|
| Interfaces | `ros2 interface list` | Mensajes, servicios y acciones. |
| Texto de la demo | `ros2 interface show std_msgs/msg/String` | `string data`. |
| Estado | `ros2 interface show turtlesim/msg/Pose` | Posición, rumbo y velocidades. |
| RGB | `ros2 interface show turtlesim/msg/Color` | Tres `uint8`. |
| Velocidad | `ros2 interface show geometry_msgs/msg/Twist` | Vectores `linear` y `angular`. |
| Distancia | `ros2 interface show sensor_msgs/msg/Range` | Rango en metros y límites del sensor. |
| Presión | `ros2 interface show sensor_msgs/msg/FluidPressure` | Presión en Pa y varianza. |
| Registro | `ros2 interface show rcl_interfaces/msg/Log` | Incluye `stamp` y `name`. |
| Evento | `ros2 interface show rcl_interfaces/msg/ParameterEvent` | Parámetros nuevos, cambiados o eliminados. |
| Interfaz local | `ros2 interface show curso_interfaces/msg/Medida` | `float32 distancia`. Requiere compilar y cargar el proyecto. |

Filtrar interfaces · Nombres del simulador.

```bash
ros2 interface list | grep turtlesim
```

| Tipos | Tamaño lógico y rango |
|---|---|
| `bool` | Valor lógico verdadero o falso. |
| `int8`, `uint8` | 8 bits. −128 a 127 o 0 a 255. |
| `int16`, `uint16` | 16 bits. −32.768 a 32.767 o 0 a 65.535. |
| `int32`, `uint32` | 32 bits. −2³¹ a 2³¹−1 o 0 a 2³²−1. |
| `int64`, `uint64` | 64 bits. −2⁶³ a 2⁶³−1 o 0 a 2⁶⁴−1. |
| `float32`, `float64` | 32 y 64 bits, alrededor de 7 y 15–16 cifras significativas. |
| `string` | Texto de longitud variable, eventualmente acotada. |

El tipo fija la estructura. Verificá también la unidad acordada, el rango físicamente posible, la antigüedad y la incertidumbre. Un `float32` puede contener un valor obsoleto, infinito o NaN.

<a id="cs-medir"></a>

## 10 · ¿Con qué frecuencia llegan las mediciones?

🐳 **CONTENEDOR · CONSULTA** · Mantené la observación varios segundos. Ctrl+C para terminar.

| Tarea | Comando | Qué mirar |
|---|---|---|
| Frecuencia recibida | `ros2 topic hz /turtle1/pose` | Unos 62,5 Hz en nuestra sesión. |
| Caudal recibido | `ros2 topic bw /turtle1/pose` | Unos 1,5 KB/s y 24 bytes por muestra serializada. |
| Requisitos de demora | `ros2 topic delay --help` | En Humble requiere `header.stamp`. |
| Sensor con cabecera | `ros2 topic delay /range` | Solo si existe ese canal con marcas válidas, por ejemplo `sensor_msgs/msg/Range`. |

`Pose` carece de cabecera. Para estimar la demora hay que conocer el significado de la marca y comparar relojes compatibles. `delay` mide hasta la observación de la herramienta.

- `average rate` indica frecuencia media. Período medio `T = 1/f` en segundos. `T_ms = 1000/f_Hz` da 16 ms a 62,5 Hz.
- `min` y `max` en `hz` son intervalos extremos entre llegadas. `std dev` mide su dispersión y `window` indica cuántas observaciones intervienen.
- En `bw`, `mean` es el tamaño medio. `BW ≈ frecuencia × tamaño serializado`. En el ejemplo, 62,5 × 24 = 1.500 bytes/s. Quedan fuera cabeceras de transporte, descubrimiento, retransmisiones y otros canales.

Son mediciones de una suscripción. No garantizan que todas las muestras se entreguen ni revelan por sí solas el período interno del controlador.

<a id="cs-publicar"></a>

## 11 · Quiero enviar una orden a TurtleSim

🐳 **CONTENEDOR · ATENCIÓN · Solo TurtleSim aislado**. Antes de publicar comprobá `ros2 topic info /turtle1/cmd_vel -v`. Debe estar esperando únicamente tu simulador. Cerrá el mando y cualquier otro publicador propio. Si aparecen receptores ajenos, no publiques.

| Movimiento simulado | Comando |
|---|---|
| Avanzar | `ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}}"` |
| Retroceder | `ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: -1.0}}"` |
| Girar | `ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{angular: {z: 1.0}}"` |
| Avanzar y girar | `ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}, angular: {z: 0.5}}"` |
| Solicitar cero | `ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{}"` |
| Repetir a 10 Hz | `ros2 topic pub --rate 10 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}}"` |

Las comillas agrupan el mensaje YAML. Dejá un espacio tras cada `:`. Los campos omitidos toman sus valores predeterminados, cero en este Twist. `--once` envía un mensaje y `--rate 10` pide diez por segundo hasta Ctrl+C. Pedís velocidad, no distancia. Detener el publicador no envía cero. La reacción depende del receptor. Contrastá la parada observando la pose.

<a id="cs-tortuga"></a>

## 12 · TurtleSim de un vistazo

🐳 **CONTENEDOR · ATENCIÓN · Solo TurtleSim** · Alternativas a `make sim` y `make mando`. Usá dos aulas distintas y evitá duplicar los procesos.

| Tarea | Comando | Resultado |
|---|---|---|
| Abrir simulador | `ros2 run turtlesim turtlesim_node` | Ventana y nodo `/turtlesim`. |
| Tomar el mando | `ros2 run turtlesim turtle_teleop_key` | Flechas con foco en esta terminal. |

[![El trazo queda detrás de la tortuga al avanzar hacia la derecha](figuras/02-11-tortuga-y-trazo.webp)](figuras/02-11-tortuga-y-trazo.webp)

*La punta del trazo marca el centro. Con rumbo cero, avanzar aumenta x. Con un cuarto de vuelta positivo, aumenta y.*

| Tópico | Tipo | Función |
|---|---|---|
| `/turtle1/cmd_vel` | `geometry_msgs/msg/Twist` | Orden local. `linear.x` avance en u/s, `angular.z` giro en rad/s, positivo antihorario. |
| `/turtle1/pose` | `turtlesim/msg/Pose` | Estado global. `x` derecha, `y` arriba, `theta` rumbo en radianes. `linear_velocity` en u/s y `angular_velocity` en rad/s. |
| `/turtle1/color_sensor` | `turtlesim/msg/Color` | Color. `r` rojo, `g` verde y `b` azul de 0 a 255 en la capa de trazos. |

🐍 **PYTHON** · En el intérprete `python3`. Media vuelta equivale a π rad. Grados = radianes × 180/π.

```python
import math
print(math.degrees(2.016))  # aproximadamente 115,51°
print(math.radians(90))     # aproximadamente 1,571 rad
```

<a id="cs-servicios"></a>

## 13 · Quiero borrar el trazo o reiniciar la escena

🐳 **CONTENEDOR** · Adelanto de la [Clase 06](clases/06.md). Consultá el tipo y el nombre antes de llamar. Con TurtleSim solo en tu aula, guardá cualquier captura que quieras conservar.

| Tarea | Comando | Resultado |
|---|---|---|
| Ver servicios | `ros2 service list` | Servicios visibles. |
| Servicios y tipos | `ros2 service list -t` | Nombre e interfaz. |
| Tipo de limpieza | `ros2 service type /clear` | `std_srvs/srv/Empty`. |
| Solicitud y respuesta | `ros2 interface show std_srvs/srv/Empty` | Sin campos a ambos lados de `---`. |
| ⚠️ Borrar trazos | `ros2 service call /clear std_srvs/srv/Empty "{}"` | Conserva las tortugas en su lugar. |
| ⚠️ Reiniciar escena | `ros2 service call /reset std_srvs/srv/Empty "{}"` | Borra los trazos y recrea la tortuga inicial. El proceso sigue activo. |

<a id="cs-bag"></a>

## 14 · Quiero guardar y repetir un experimento

🐳 **CONTENEDOR · ATENCIÓN** · [Clase 09](clases/09.md). En una carpeta persistente con espacio libre, por ejemplo `cd ~/ros2_ws/practicas`, elegí **una** grabación. Usá un nombre nuevo. Generá tráfico en otra terminal y cerrá la grabación con Ctrl+C antes de consultar.

| Tarea | Comando | Resultado |
|---|---|---|
| Guardar registros | `ros2 bag record /parameter_events /rosout` | Carpeta con nombre automático. |
| Grabar la sesión | `ros2 bag record -o experimento_02 /turtle1/cmd_vel /turtle1/pose /rosout /parameter_events` | Carpeta `experimento_02`. |
| Todos los visibles | `ros2 bag record -a` | Revisá espacio y posibles datos privados. |
| Inspeccionar | `ros2 bag info experimento_02` | Duración, almacenamiento, tipos y conteo por tópico. |

En SQLite3, `.db3` guarda mensajes serializados y `metadata.yaml` describe la grabación. CDR es la representación binaria habitual de los mensajes. Verificá el almacenamiento y la serialización en el informe. Un canal sin mensajes no aporta evidencia de tráfico.

> ⚠️ **ATENCIÓN** · Reproducir vuelve a publicar y puede activar receptores compatibles. Solo en simulación aislada, sin hardware ni consumidores de órdenes. Para analizar una lectura, seleccioná primero pose.

| Tarea | Comando | Resultado |
|---|---|---|
| Solo pose | `ros2 bag play experimento_02 --topics /turtle1/pose` | Alimenta observadores de pose. |
| Mitad de velocidad | `ros2 bag play experimento_02 --rate 0.5 --topics /turtle1/pose` | Estira los intervalos de reproducción. |
| Repetir pose | `ros2 bag play experimento_02 --loop --topics /turtle1/pose` | Termina con Ctrl+C. |
| Toda la bolsa | `ros2 bag play experimento_02` | Incluye órdenes si se grabaron. |

Reproducir mediciones permite volver a probar un algoritmo. El registro no responde a las nuevas decisiones del controlador ni reproduce necesariamente los tiempos del sistema físico.

<a id="cs-qos"></a>

## 15 · ¿Son compatibles los dos extremos?

🧪 **AVANZADO · CONTENEDOR** · [Clase 08](clases/08.md). En `ros2 topic info /rosout -v` compará lo **ofrecido** por cada publicador con lo **solicitado** por cada suscriptor. Verificá las opciones de Humble con `ros2 topic echo --help`.

| Política | Qué cambia |
|---|---|
| Reliability | Esfuerzo de entrega y reintentos. |
| Durability | Posibilidad de recibir historia de un escritor todavía vivo. |
| History | Conservar las últimas muestras o intentar conservar todas. |
| Depth | Límite de muestras por instancia con `keep_last`. No es un tope acumulado. |
| Lifespan | Vigencia de cada muestra antes de expirar. |
| Deadline | Intervalo comprometido o esperado de actualizaciones. Distinto del plazo que calcula el barrido del curso. |
| Liveliness | Cómo indica el escritor que sigue presente. |

**Reliability** · Filas del publicador, columnas del suscriptor.

| Ofrece ↓ / Pide → | best_effort | reliable |
|---|---|---|
| best_effort | Sí | No |
| reliable | Sí | Sí |

**Durability** · Misma lectura. Con solicitud volatile cuentan las novedades tras la conexión.

| Ofrece ↓ / Pide → | volatile | transient_local |
|---|---|---|
| volatile | Sí | No |
| transient_local | Sí | Sí |

Compará cada política por separado. Un sí en una matriz no resuelve otra incompatibilidad. `best_effort` y `reliable` no seleccionan directamente UDP y TCP. MQTT también ofrece garantías de entrega, pero sus niveles 0, 1 y 2 se aplican a intercambios del protocolo y no sustituyen este conjunto de políticas.

| Para cambiar | Elegí una opción por fila |
|---|---|
| Fiabilidad | `--qos-reliability reliable` o `--qos-reliability best_effort` |
| Durabilidad | `--qos-durability volatile` o `--qos-durability transient_local` |
| Historia | `--qos-history keep_last` o `--qos-history keep_all`, según recursos |
| Profundidad | `--qos-depth 5` o `--qos-depth 100` con `keep_last` |

Para ver nombres de emisores, incluidos posibles registros previos de escritores compatibles, ejecutá en 🐳

```bash
ros2 topic echo /rosout \
  --field name \
  --qos-reliability reliable \
  --qos-durability transient_local \
  --qos-history keep_last \
  --qos-depth 100
```

<a id="cs-grafico"></a>

## 16 · Quiero ver conexiones, curvas o registros

🐳 **CONTENEDOR** · Con pantalla autorizada. En esta imagen, Plot y Console se invocan por paquete.

| Tarea | Comando | Uso |
|---|---|---|
| Grafo ROS | `rqt_graph` | También `make grafico` en la PC. |
| Paneles | `rqt` | Abrí complementos desde Plugins. |
| Curvas | `ros2 run rqt_plot rqt_plot` | Probá el campo `/turtle1/pose/x`. |
| Registros | `ros2 run rqt_console rqt_console` | Filtrá mensajes de log por nodo o severidad. |
| Espacio 3D | `rviz2` | Requiere datos y un marco fijo apropiado. |

[![Vista activa de talker a chatter y de chatter a listener](figuras/02-01-chatter-activo.webp)](figuras/02-01-chatter-activo.webp)

*Óvalo = nodo. Rectángulo = tópico. Para comprobar tráfico, contrastá la conexión con echo.* [Comparar la vista all](figuras/02-02-chatter-todos.webp) · [Solo nodos](figuras/02-05-solo-nodos.webp).

| Control | Cómo leerlo |
|---|---|
| Nodes only | Tópicos como etiquetas sobre las flechas entre nodos. |
| Nodes/Topics (active) | Prioriza caminos activos. |
| Nodes/Topics (all) | Incluye extremos sin pareja si los filtros lo permiten. |
| Refresh | Actualiza el dibujo después del descubrimiento. |
| Hide Dead sinks | Oculta tópicos sin suscriptores. |
| Hide Leaf topics | Oculta tópicos de una sola conexión e implica el filtro anterior. |
| Hide Debug / Hide Params | Ocultan conexiones de diagnóstico o parámetros. Desmarcalos para investigar. |
| Namespaces / Actions | Agrupan nombres y canales de acciones. Desagrupá para inspeccionar el detalle. |

<a id="cs-build"></a>

## 17 · Quiero compilar y encontrar mi paquete

🐳 **CONTENEDOR · ATENCIÓN** · [Clase 04](clases/04.md). Empezá en una sesión con la base de Humble. Elegí una compilación. Desde la PC, `make build` usa `--symlink-install --base-paths src` y limita la búsqueda a las fuentes del curso.

| Tarea | Comando | Resultado |
|---|---|---|
| Ir al workspace | `cd ~/ros2_ws` | Debe contener `src`. |
| Descubrir fuentes | `colcon list` | Nombres y rutas. Puede encontrar paquetes en prácticas. |
| Construcción habitual | `colcon build` | Construye los paquetes descubiertos. |
| Enlazar fuentes | `colcon build --symlink-install` | Usa enlaces donde es posible. |
| Solo Python local | `colcon build --packages-select avances` | Selecciona el paquete, no construye automáticamente dependencias ausentes. |
| Solo interfaces | `colcon build --packages-select curso_interfaces` | Genera la interfaz local Medida. |
| Cargar instalación | `source install/local_setup.bash` | En cada terminal que la necesite, con la base cargada. |

| Archivo o carpeta | Para qué sirve |
|---|---|
| `package.xml` | Identidad, dependencias y tipo de construcción. |
| `setup.py` y `setup.cfg` | Empaquetado Python, puntos de entrada y destino de ejecutables. |
| `resource` | Marcador del paquete Python para el índice de ament. |
| `CMakeLists.txt` | Reglas de construcción y generación de interfaces. |
| `.msg` | Definición de campos de un mensaje. |
| `install` | Resultados localizables tras cargar el entorno. |

<a id="cs-python"></a>

## 18 · Quiero leer una pose desde Python

🐍 **PYTHON** · [Clase 02](clases/02.md) y [Clase 03](clases/03.md). Programa completo para un archivo `mi_grados.py`. Si estás resolviendo el ejercicio, intentá primero la conversión por tu cuenta.

<details>
<summary>Mostrar el lector ejecutable</summary>

```python
import math
import rclpy
from rclpy.executors import ExternalShutdownException
from turtlesim.msg import Pose


def mostrar(pose):
    print(f'x={pose.x:.3f} y={pose.y:.3f} rumbo={math.degrees(pose.theta):.2f}°')


rclpy.init()
nodo = rclpy.create_node('lector_pose')
nodo.create_subscription(
    Pose,
    '/turtle1/pose',
    mostrar,
    1
)
try:
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
```

</details>

| Argumento | Función |
|---|---|
| `Pose` | Clase del mensaje esperado. |
| `'/turtle1/pose'` | Canal al que se suscribe el nodo. |
| `mostrar` | Función que el ejecutor llamará con el mensaje. Se pasa sin paréntesis. |
| `1` | Profundidad de la cola con KEEP_LAST. No establece una frecuencia. |

**Referencia de API.** Fragmentos de un programa. `Tipo`, `tema`, `mensaje` y `accion` representan objetos que tenés que definir.

| Tarea | Expresión | Efecto |
|---|---|---|
| Preparar ROS | `rclpy.init()` | Inicializa el contexto. |
| Crear nodo | `nodo = rclpy.create_node('lector_pose')` | Asigna identidad. |
| Crear emisor | `pub = nodo.create_publisher(Tipo, tema, 10)` | Crea un publicador. |
| Registrar lector | `nodo.create_subscription(Pose, '/turtle1/pose', mostrar, 1)` | Asocia el callback. |
| Programar tarea | `nodo.create_timer(0.1, accion)` | Período solicitado en segundos. |
| Publicar | `pub.publish(mensaje)` | Envía una instancia del tipo acordado. |
| Esperar trabajo | `rclpy.spin(nodo)` | Atiende callbacks hasta interrumpir. |
| Un turno | `rclpy.spin_once(nodo, timeout_sec=0.1)` | Atiende un trabajo o vence la espera. |
| Liberar nodo | `nodo.destroy_node()` | Destruye sus recursos. |
| Cerrar contexto | `rclpy.shutdown()` | Cierra un contexto inicializado. |
| Cierre condicional | `rclpy.try_shutdown()` | Alternativa si puede estar ya cerrado. |

**Intérprete interactivo.** En 🐳 con `curso_interfaces` compilado y cargado, entrá con `python3`. Pegá estas líneas sin el indicador de Python. Ctrl+D para salir.

```python
import inspect
from curso_interfaces.msg import Medida
mensaje = Medida()
print(type(mensaje))
print(inspect.getfile(Medida))
print(inspect.getsource(Medida))
print(Medida.get_fields_and_field_types())
```

**Clase 03 · ¿Está escuchando o solo lo descubrí?** En 🐳 Observador (E), `ros2 topic echo /turtle1/cmd_vel geometry_msgs/msg/Twist` permite esperar antes de abrir el simulador. En 🐳 Consultas (A), `ros2 node info /sensor` muestra servicios y `timeout 5s ros2 param list /sensor` prueba si responde en el [laboratorio multinodo](clases/03.md#camino03). Leé la respuesta incluso si `echo $?` da cero. El PID se contrasta con `ps -eo pid,args` en el mismo contenedor. Para ejecutar scripts en C, cerrá primero tu mando y entrá al aula.

<a id="cs-linux"></a>

## 19 · Quiero capturar texto y contar mensajes

🐳 **CONTENEDOR** · Usá Bash. Ctrl+C interrumpe el proceso en primer plano. Ctrl+D en una línea vacía indica fin de entrada. `exit` sale de la sesión actual.

| Tarea | Comando | Qué mirar |
|---|---|---|
| Hora de referencia | `date +%s%N` | Nanosegundos del reloj de calendario, no monotónico. |
| Leer archivo | `cat /tmp/rosout.txt` | Texto completo. |
| Ver comienzo | `head /tmp/rosout.txt` | Primeras líneas. |
| Ver final | `tail /tmp/rosout.txt` | Últimas líneas. |
| Contar líneas | `wc -l /tmp/rosout.txt` | Incluye separadores. |
| Buscar fuentes | `find ~/ros2_ws/src -name '*.msg'` | Archivos de interfaz. |
| Escuchar sin imprimir | `ros2 topic echo /turtle1/pose > /dev/null` | Sigue existiendo el suscriptor. |

⚠️ **ATENCIÓN** · `> archivo` reemplaza su contenido. `>> archivo` agrega al final. Usá un nombre libre en ambos comandos. `/tmp` es temporal.

```bash
PYTHONUNBUFFERED=1 timeout 10s \
  ros2 topic echo /rosout --field name \
  > /tmp/rosout.txt
```

`PYTHONUNBUFFERED=1` evita que Python retenga la salida al redirigirla. Al vencer, `timeout` suele devolver 124. Comprobalo inmediatamente con `echo $?`. Que termine por tiempo no asegura que haya recibido mensajes.

```bash
grep -v '^---' /tmp/rosout.txt | sort | uniq -c
```

`grep` filtra y `grep -v` excluye los separadores. Cada tubería (`|`) pasa la salida a la siguiente orden. `sort` agrupa nombres iguales y `uniq -c` cuenta repeticiones consecutivas.

<a id="cs-practicas"></a>

## 20 · Quiero repetir una práctica de comunicaciones

🐳 **CONTENEDOR** · Primero ejecutá `cd ~/ros2_ws/practicas/02`. Después probá cada programa por separado. [Guía completa, parámetros y archivos](../ros2_ws/practicas/02/README.md).

| Tarea | Comando | Qué mide |
|---|---|---|
| Pose en grados | `python3 grados.py` | Referencia esencial para comparar con tu `mi_grados.py`. Requiere TurtleSim. |
| Registros históricos | `python3 analisis_qos.py` | Compara marcas con el inicio. Prepará antes `/tmp/inicio.txt` y `/tmp/captura.yaml` según la guía. |
| Comparar lenguajes | `python3 ensayo_latencia.py --segundos 5 --repeticiones 1` | Intervalo entre logs correlacionados de las demos. |
| Barrido avanzado | `python3 barrido_frecuencia.py --hz 10 100 1000 --segundos 10` | Separa atraso del emisor, envío a callback y vencimiento de ciclo. |

🧪 **AVANZADO** · Las dos últimas pruebas crean directorios de resultados en la carpeta actual. Reservá el laboratorio para evitar interferencias. Un registro faltante por sí solo no identifica la causa.

<a id="cs-fallas"></a>

## 21 · 🩺 Algo no funciona, ¿por dónde empiezo?

🔍 **CONSULTA** · Salvo que diga HOST o PYTHON, probá en 🐳 CONTENEDOR. Guardá el primer error y cambiá una condición por vez.

| Síntoma | Posible causa | Comando de diagnóstico | Acción recomendada |
|---|---|---|---|
| `ros2: command not found` | Terminal incorrecta o base sin cargar | `which ros2` | Desde HOST entrá con `make aula`. Revisá [source](#cs-source). |
| `ModuleNotFoundError: No module named 'rclpy'` | Python de la PC | `which python3` | Compará versiones y repetí la importación en el aula. |
| `Could not determine the type for the passed topic` | Nadie anuncia el tipo | `ros2 topic list -t` | Corregí el nombre o usá [tipo explícito](#cs-echo). |
| `Package not found` | Paquete ausente o invisible | `ros2 pkg prefix avances` | Comprobá nombre, fuentes, compilación y entorno. |
| Tópico visible y silencio | Nadie publica ahora | `ros2 topic info /turtle1/cmd_vel -v` | Revisá el foco del mando y el tráfico real en TurtleSim. |
| Nodo ausente del gráfico | Vista filtrada | `ros2 node list --all` | Elegí *all*, revisá Hide y refrescá. |
| Dos nodos no se descubren | Diferente dominio o alcance | `echo "$ROS_DOMAIN_ID $ROS_LOCALHOST_ONLY"` | Compará las dos sesiones y sus RMW. Relanzá solo tus procesos con el entorno correcto. |
| Publicador sin lector | Falta iniciar el consumidor | `ros2 topic info /turtle1/pose` | Abrí un lector y repetí el conteo. |
| Lector sin publicador | Emisor ausente o nombre distinto | `ros2 node info /turtlesim` | Revisá nombre completo y arrancá el emisor esperado. |
| QoS incompatible | El lector exige más de lo ofrecido | `ros2 topic info /rosout -v` | Contrastá [las dos matrices](#cs-qos). |
| TurtleSim sin ventana | Pantalla o X11 | HOST `make diagnostico` | Revisá DISPLAY y autorización en [entorno](entorno.md). |
| Mesa, OpenGL o libGL | Dispositivos o permisos | HOST `make gpu` | Revisá grupos, renderizador y acceso a /dev/dri. |
| Las flechas no mueven la tortuga | Foco fuera del mando | `ros2 topic echo /turtle1/cmd_vel` | Dale foco al mando (C), pulsá una flecha y buscá el Twist. |
| Contenedor detenido | Servicio inactivo | HOST `make estado` | Si el laboratorio está libre, usá `make iniciar`. |
| Pasan las pruebas pero falla el diagnóstico | Las pruebas usan Python puro | HOST `make diagnostico` | Seguí la primera comprobación fallida del entorno. |
| Paquete compilado ausente de la lista | Terminal abierta antes del build | `echo "$AMENT_PREFIX_PATH"` | Cargá el overlay en esa terminal. |
| Un float rechaza un entero | Tipo de asignación incorrecto | `ros2 interface show curso_interfaces/msg/Medida` | PYTHON usá `mensaje.distancia = 1.0`. |
| Captura por tubería vacía | Buffer, falta de tráfico o filtro | `wc -l /tmp/rosout.txt` | Comprobá la salida sin filtros y [capturá sin buffer](#cs-linux). |

<a id="cs-arbol"></a>

## 22 · No recibo mensajes de un tópico

[![Diez decisiones para seguir un mensaje desde el entorno hasta el callback. Si una comprobación falla, seguí su rama de corrección y repetí el paso](figuras/cheatsheet-diagnostico.svg)](figuras/cheatsheet-diagnostico.svg)

**Lectura rápida en texto.** Si la respuesta es sí, seguí hacia abajo. Si es no, revisá esa fila y volvé a medir. Compará los conteos antes y después de abrir herramientas.

| Paso | Comprobación | Si falla |
|---|---|---|
| 1 | ¿Estás en el aula correcta? | HOST `make estado` y `make aula`. |
| 2 | ¿Está inicializado ROS? | Revisá `which ros2`, `ROS_DISTRO` y `rclpy.init()`. |
| 3 | ¿Coinciden dominio y alcance? | Compará dominio, alcance, RMW y namespaces. |
| 4 | ¿Aparece el nodo? | `ros2 node list --all` y revisá el primer error del proceso. |
| 5 | ¿Aparece el tópico? | `ros2 topic list -t` y revisá nombres y remapeos. |
| 6 | ¿Hay publicador? | `ros2 topic info /turtle1/pose`. Comprobá el emisor. |
| 7 | ¿Coincide el tipo? | Contrastá `ros2 topic type /turtle1/pose` con la suscripción. |
| 8 | ¿Son compatibles los perfiles? | `ros2 topic info /turtle1/pose -v` y [matrices](#cs-qos). |
| 9 | ¿Hay tráfico? | Verificá `publish` y `ros2 topic echo /turtle1/pose --once`. |
| 10 | ¿Se ejecuta el callback? | Revisá `spin`, bloqueos y errores. Registrá la entrada. |

Si llega al callback, seguí el dato hasta su uso. Contrastá unidades, antigüedad y filtros de tu propia aplicación.

[Volver al inicio rápido](#cs-inicio) · [Índice del curso](CURSO.md) · [Repositorio](https://github.com/RobAxt/ros2-humble-course)
