# 🐢 ROS 2 Humble · De la primera orden a la supervisión de un robot

**Laboratorio de ROS 2 · 10 encuentros de 2 horas · Nivel inicial**  
Material del alumno y guía docente. La duración es una propuesta. Todas las prácticas principales se hacen en la PC, con el robot apagado. La última sección vincula cada ejercicio con los PDF y archivos de Hiwonder.

**Pregunta del curso.** En una pantalla ves una posición que no cambia. ¿El robot se detuvo, se perdió la comunicación o el sensor sigue enviando el mismo valor? Vas a construir una respuesta medible y a explicar qué sigue sin poder saberse.

[Índice de prácticas y anexos](../curso/README.md) · [Plantilla de bitácora](../curso/plantillas/bitacora.md)

## 1 · ¿Qué es ROS 2 y qué tópicos aparecen al empezar?

**ROS 2** reúne bibliotecas y herramientas para construir programas de robótica que intercambian datos. Humble es la distribución que usamos. TurtleSim simula una tortuga y nos permite ver qué efecto tiene cada orden. Docker proporciona el entorno donde corren los programas.

Imaginá que manejás la tortuga con el teclado. Un programa interpreta las flechas y otro calcula el movimiento. ¿Cómo llega la orden de uno al otro?

- Un **nodo** es un participante del sistema. Un proceso puede contener varios nodos.
- Un **tópico** es un canal con nombre. Su tipo de mensaje define qué campos se intercambian.
- Un **publicador** envía mensajes. Un **suscriptor** recibe los que se publican en ese tópico con un tipo y políticas de comunicación compatibles.
- El **grafo de ROS 2** describe a los nodos y sus conexiones. La terminal permite inspeccionarlo. Un comando como `ros2 topic echo` también crea un suscriptor.

### Preparar el entorno

En la PC ubicá el proyecto en `~/robots_workspace/Containers/Curso-ROS2`. Para instalar los requisitos consultá el [README](../README.md). Si ya tenés el servicio activo, podés pasar directamente a `make aula`.

```bash
cd ~/robots_workspace/Containers/Curso-ROS2
make iniciar
make diagnostico
make aula
```

Las órdenes **make** se ejecutan en la PC desde esa carpeta. Las órdenes **ros2** y **python3** van dentro del aula. Usá una terminal por proceso. Ctrl+C interrumpe una observación y exit sale del aula. El aula usa el dominio 25 y comunicación local. Los comandos alternativos make entrar, make tortuga y make teclado pueden usar otro dominio.

### Primera medición sin tortuga

Dejá cerrados el simulador, el mando y el monitor. En la terminal A, dentro del aula, ejecutá las órdenes de a una.

```bash
printenv ROS_DISTRO ROS_DOMAIN_ID ROS_LOCALHOST_ONLY
ros2 pkg prefix turtlesim
ros2 node list
ros2 topic list -t
```

Esperá Humble (humble), 25 y 1. La ruta del paquete indica que está instalado. La lista de nodos puede estar vacía. Aunque todavía no arrancaste el simulador, es habitual encontrar estos dos tópicos de infraestructura.

| Tópico | Tipo | Qué transporta |
|---|---|---|
| `/rosout` | `rcl_interfaces/msg/Log` | Registros de los nodos, con nivel, nombre y texto. |
| `/parameter_events` | `rcl_interfaces/msg/ParameterEvent` | Avisos de parámetros creados, modificados o eliminados. |

La propia herramienta de consulta puede participar en el grafo. La lista depende de los procesos activos. Ver el nombre de un tópico no implica que estén llegando mensajes.

**Experimento.** En A ejecutá `ros2 topic echo /rosout`. En una terminal B de la PC ejecutá `make sim`. Buscá el mensaje de creación de la tortuga y frená el observador con Ctrl+C. Si no lo capturaste, seguí con la inspección. Repetí `ros2 node list` y `ros2 topic list -t`. Anotá qué apareció. ¿Qué diferencia hay entre un paquete instalado y un nodo activo?

## 2 · Los tres tópicos de TurtleSim

Con la ventana abierta, ejecutá `ros2 node info /turtlesim` en A. Buscá los apartados Publishers y Subscribers. Leé la tabla desde el punto de vista del simulador.

| Tópico | Tipo | Papel de /turtlesim |
|---|---|---|
| `/turtle1/cmd_vel` | `geometry_msgs/msg/Twist` | Recibe velocidad de avance y giro. |
| `/turtle1/pose` | `turtlesim/msg/Pose` | Publica posición, orientación y velocidades. |
| `/turtle1/color_sensor` | `turtlesim/msg/Color` | Publica el color RGB bajo la tortuga. |

### Leer la telemetría en reposo

```bash
ros2 interface show turtlesim/msg/Pose
ros2 topic echo /turtle1/pose --once
ros2 interface show turtlesim/msg/Color
ros2 topic echo /turtle1/color_sensor --once
ros2 topic hz /turtle1/pose
```

Anotá x, y y theta (rumbo en radianes). Cortá hz con Ctrl+C tras diez segundos. Si la posición permanece fija, ¿cómo sabés que seguís recibiendo muestras? Pose no incluye la hora de adquisición. La frecuencia observada mide recepción.

### Seguir una orden desde el teclado

En una tercera terminal C de la PC ejecutá `make mando`. En A inspeccioná el canal de órdenes.

```bash
ros2 topic info /turtle1/cmd_vel -v
ros2 interface show geometry_msgs/msg/Twist
ros2 topic echo /turtle1/cmd_vel
```

Con el foco en C pulsá ↑, ← y ↑. Identificá qué tecla cambia linear.x (avance sobre el eje de la tortuga) y cuál cambia angular.z (giro en rad/s). En A cortá echo y volvé a leer la pose. Compará diez segundos en reposo y diez con movimiento. En otra terminal de la PC, `make grafico` muestra las conexiones.

```text
Teclado → /turtle1/cmd_vel → /turtlesim → /turtle1/pose → observador
                                       ↘ /turtle1/color_sensor
```

**Reto de parámetros.** Cerrá el mando y abrí en C un aula con `make aula`. En A observá `ros2 topic echo /parameter_events`. En C consultá `ros2 param get /turtlesim background_r`, anotá el valor y elegí otro entre 0 y 255 con `ros2 param set /turtlesim background_r 180`. Buscá background_r en el evento y restaurá el valor inicial. Cerrá el observador.

### Del comando manual al primer programa

Con espacio para avanzar, leé la pose en A. En C ejecutá esta orden una vez y esperá dos segundos.

```bash
ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}, angular: {z: 0.0}}"
```

Volvé a medir la pose. El valor 1.0 es una velocidad, no una posición de destino. Si cambió el rumbo, el avance puede modificar tanto x como y.

**Entrega.** En `~/ros2_ws/bitacora.md` registrá una predicción, una salida observada y una conclusión. Indicá quién publica y quién recibe en cada uno de los cinco tópicos estudiados. Usá `ros2 topic info -v` con el nombre del tópico para verificarlo.

### Taller de Python con la tortuga

Abrí la [guía de Python](../curso/01_turtlesim/README.md) o leé `cat ~/curso/01_turtlesim/README.md` dentro del aula. Empezá por crear tu copia de trabajo.

```bash
mkdir -p ~/ros2_ws/src/fundamentos_python
cp -n ~/curso/01_turtlesim/*.py ~/ros2_ws/src/fundamentos_python/
cd ~/ros2_ws/src/fundamentos_python
python3 01_movimiento.py
```

Compará el objeto impreso con Twist. ¿Qué falta para que llegue al simulador? Probá `python3 02_publicar.py` y observá el tópico en otra aula. Antes de la clase 3 completá las prácticas 03 y 04 de posición y color. En la clase 4 retomá 05 y 06 para trabajar con tiempos y distancia. Los ejemplos de instrumentación quedan como consulta opcional.

## 3 · 🧱 Del script al paquete ejecutable

**Lecturas 5, 6 y 7.** Un workspace agrupa paquetes. `src` contiene fuentes, `build` es el área de construcción, `install` contiene los resultados utilizables y `log` guarda los registros de compilación. `source` modifica la terminal actual para que encuentre esos resultados.

🐳 Vamos a construir un paquete nuevo. Usá un nombre libre y ejecutá la creación una sola vez. Si ya existe `pulso_aula`, revisá su contenido antes de continuar.

```bash
cd ~/ros2_ws/src
ros2 pkg create pulso_aula --build-type ament_python --node-name pulso --dependencies rclpy std_msgs
cd ~/ros2_ws
colcon build --symlink-install --packages-select pulso_aula
source install/setup.bash
ros2 pkg executables pulso_aula
ros2 run pulso_aula pulso
```

Abrí `src/pulso_aula/setup.py` y buscá `console_scripts`. Seguí el nombre `pulso` hasta la función `main`. En otra terminal probá localizar el paquete antes y después de ejecutar `source ~/ros2_ws/install/setup.bash`.

**Entrega.** Documentá el nombre del paquete, el ejecutable y el módulo Python. Si falta `colcon`, usá `command -v colcon` para confirmarlo y agregá `python3-colcon-common-extensions` a la instalación del Dockerfile antes de reconstruir.

## 4 · 📨 Crear telemetría con Python

Con TurtleSim activo, completá los ejercicios 05 y 06 de la guía de Python. Compará el bucle que dibuja un arco con el temporizador que publica distancia. Después cerrá los ejemplos y el simulador para trabajar con pulso.

**Lecturas 8 y 11.** Una función de retorno o *callback* se ejecuta cuando ocurre un evento. Un temporizador genera eventos periódicos. `rclpy.spin` mantiene al nodo atendiendo esos eventos. Una cola de profundidad 10 guarda muestras pendientes y no establece la frecuencia de emisión.

🐳 El archivo propio `/curso/02_telemetria/pulso.py` publica un número de secuencia. Leelo con `cat /curso/02_telemetria/pulso.py`. Copialo únicamente sobre el ejemplo recién generado en la clase 3. La opción `-i` permite confirmar la sustitución.

```bash
cd ~/ros2_ws
cp -i /curso/02_telemetria/pulso.py src/pulso_aula/pulso_aula/pulso.py
colcon build --symlink-install --packages-select pulso_aula
source install/setup.bash
ros2 run pulso_aula pulso
```

🐳 En otra terminal observá `ros2 topic echo /curso/pulso` y luego `ros2 topic hz /curso/pulso`. En tu copia cambiá el intervalo de 0,5 a 0,2 segundos. Reiniciá el nodo y medí otra vez. Si tu instalación no refleja la edición, repetí la compilación y la carga del entorno.

**Entrega.** Compará los valores medidos con 1 dividido por el período. Explicá qué podés inferir si la primera secuencia observada es 47. ¿Se perdieron 46 mensajes o el observador empezó tarde? Diseñá una segunda prueba.

## 5 · 🤝 Elegir entre tópico, servicio y acción

**Lecturas 9, 10 y 11.** Un tópico transmite una secuencia. Un servicio vincula una solicitud con una respuesta. Una acción permite seguir una meta, recibir avances y obtener un resultado. La posibilidad de solicitar cancelación no garantiza que un servidor la acepte.

🖥️ Dejá solo `make sim`. 🐳 Creá una segunda tortuga y solicitá que la primera gire hasta un ángulo absoluto de 1,57 radianes. Empezá con el simulador recién abierto.

```bash
ros2 service list -t
ros2 interface show turtlesim/srv/Spawn
ros2 service call /spawn turtlesim/srv/Spawn "{x: 3.0, y: 4.0, theta: 0.0, name: 'auxiliar'}"
ros2 action list -t
ros2 interface show turtlesim/action/RotateAbsolute
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 1.57}" --feedback
```

Repetí la creación con el mismo nombre. Revisá también la terminal del simulador. Si el segundo giro termina enseguida, compará el ángulo actual con la meta.

**Entrega.** Elegí una interfaz para informar presión periódica, consultar una configuración y seguir una inspección de varios minutos. Justificá cada decisión por la información que necesita el solicitante.

## 6 · 🎛️ Parámetros, nombres y arranque coordinado

**Lecturas 12 y 15.** Un parámetro pertenece a un nodo. Cambiarlo durante la ejecución no edita automáticamente su configuración de inicio. El remapeo cambia el nombre que usa una conexión sin editar el código.

🐳 Cerrá las simulaciones anteriores. En A ejecutá:

```bash
ros2 run turtlesim turtlesim_node --ros-args -r __node:=sim_a -p background_r:=180 -r /turtle1/pose:=/aula/pose
```

🐳 En B verificá qué cambió:

```bash
ros2 param get /sim_a background_r
ros2 param set /sim_a background_r 30
ros2 topic list
ros2 topic echo /aula/pose --once
cd ~/ros2_ws
ros2 param dump /sim_a > sim_a.yaml
```

Reiniciá A con la misma orden y consultá el rojo. Después inspeccioná `/curso/03_modelo/modelo.launch.py`. Identificá los dos procesos que lanzará en la clase 9.

**Entrega.** Explicá qué pasaría con un monitor que sigue escuchando `/turtle1/pose`. Compará el reinicio de A con el caso de `param_demo` del anexo, donde el parámetro cambia sin reiniciar.

## 7 · 🌐 Descubrimiento DDS y compatibilidad QoS

**Lecturas 13 y 14.** El dominio separa grupos de descubrimiento. La política de calidad de servicio o QoS define, entre otras cosas, la fiabilidad ofrecida y solicitada. Descubrir un publicador no implica que cada suscriptor sea compatible.

🐳 Cerrá los ejercicios anteriores. En A publicá en el dominio 25:

```bash
ros2 topic pub -r 2 --qos-reliability best_effort /curso/qos std_msgs/msg/String "{data: 'muestra'}"
```

🐳 En B ejecutá por separado. `timeout` limita la espera. Una terminación por tiempo puede devolver código 124.

```bash
ros2 topic info /curso/qos -v
timeout 8 ros2 topic echo /curso/qos --qos-reliability reliable
timeout 8 ros2 topic echo /curso/qos --qos-reliability best_effort
ROS_DOMAIN_ID=26 ros2 topic list --no-daemon
ros2 topic list --no-daemon
```

Repetí cambiando la oferta de A a `reliable`. Mantené las demás condiciones. Si el descubrimiento tarda, repetí la consulta antes de concluir.

**Entrega.** Completá una matriz de dos ofertas por dos solicitudes. Anotá por separado si viste el tópico y si recibiste muestras. Conservá el mismo nombre y tipo de mensaje. El ejercicio ocurre en una sola PC, sin cambiar la configuración permanente de red.

## 8 · 📐 Dónde está el sensor según quién lo mira

**Lectura 16.** Un marco de referencia define un origen y ejes. TF2 permite expresar una ubicación respecto de otro marco. La transformación de un sensor atornillado a la base es fija. La de una base móvil respecto del entorno cambia con el tiempo.

🐳 A publica una transformación fija de un metro y sin rotación. B consulta las dos direcciones por separado.

```bash
ros2 run tf2_ros static_transform_publisher --x 1 --y 0 --z 0 --frame-id mundo --child-frame-id base
```

```bash
ros2 run tf2_ros tf2_echo mundo base
ros2 run tf2_ros tf2_echo base mundo
```

Interrumpí la primera consulta antes de iniciar la segunda. Puede aparecer un aviso inicial mientras se descubre el publicador. Cambiá la rotación del publicador agregando `--yaw 1.570796` después de detener la instancia anterior. Repetí ambas consultas.

**Entrega.** Dibujá los dos ejes. Explicá por qué invertir la transformación con rotación exige también cambiar la base en la que se expresa el desplazamiento.

## 9 · 🦾 Del modelo geométrico a la simulación

**Lecturas 17, 18 y 19.** URDF describe piezas y uniones. RViz2 visualiza datos y transformaciones. Gazebo permite simular física cuando hay un mundo, un modelo y los componentes necesarios. El modelo de aula es una base con un sensor fijo. Sus dimensiones son didácticas.

🐳 A ejecuta:

```bash
ros2 launch /curso/03_modelo/modelo.launch.py
```

En RViz elegí `base_link` como **Fixed Frame**. Agregá **RobotModel** con fuente de descripción por tópico y elegí `/robot_description`. Agregá **TF**. 🐳 En B comprobá la posición del sensor y la presencia del paquete opcional de Gazebo.

```bash
ros2 run tf2_ros tf2_echo base_link sensor
ros2 pkg prefix ros_gz_sim_demos
```

Cortá la consulta TF antes del segundo comando. Si el paquete existe y contiene el lanzamiento de la lectura 18, probá `ros2 launch ros_gz_sim_demos robot_description_publisher.launch.py` tras cerrar la primera escena. Si falta, registralo como dependencia opcional. El Dockerfile del curso no instala explícitamente ese conjunto de demos.

**Entrega.** Encontrá el desplazamiento en `/curso/03_modelo/modelo.urdf` y contrastalo con TF. Enumerá qué faltaría para simular un chasis que acelera y colisiona. La visualización y TF son suficientes para aprobar esta clase.

## 10 · 🏭 Integrador de supervisión y calidad de dato

**Lecturas 8, 12, 14 y 20.** Vas a supervisar la posición sin enviar comandos de movimiento desde el monitor. La etiqueta `SIN_ACTUALIZACION` informa que este observador dejó de recibir muestras. Por sí sola no permite identificar la causa.

1. 🖥️ A ejecuta `make monitor` **antes** de abrir el simulador. 🐳 B ejecuta `ros2 topic echo /curso/estado`. Anotá el primer estado.
2. 🖥️ C ejecuta `make sim`. No toques el teclado durante diez segundos. Anotá si la posición quieta dispara una falta de actualización.
3. 🖥️ D ejecuta `make mando`. Avanzá hacia un borde. Observá el cambio y retrocedé. El área de referencia es un cuadrado didáctico de 11 por 11, con margen inicial 1.
4. 🐳 En otra terminal cambiá el margen con `ros2 param set /supervisor margen 2.0`. Probá `-1.0` y luego restaurá `1.0`. Usá decimales porque el parámetro es de punto flotante.
5. Cerrá solo C. Medí desde la última muestra hasta el aviso. Reiniciá C y verificá la recuperación sin reiniciar A.
6. Leé `/curso/04_supervision/monitor.py`. La consola informa transiciones. El tópico publica cada 0,25 segundos aunque el estado siga igual. Verificalo con `ros2 topic hz /curso/estado`.

**Entrega final.** Presentá una captura del grafo, una tabla con cuatro transiciones y tiempos, la salida de las pruebas y una explicación de qué queda sin diagnosticar. Proponé cómo detectar un valor congelado que se sigue publicando. Considerá una marca temporal del origen o un contador. `turtlesim/msg/Pose` no incluye esos campos.

**Extensión de programación.** Copiá los archivos a un directorio propio de escritura con `mkdir -p ~/ros2_ws/reto` y `cp /curso/04_supervision/{monitor,estado,test_estado}.py ~/ros2_ws/reto/`. Agregá histéresis para entrar en alarma al llegar a 1,0 y salir al superar 1,2. Probá la secuencia 1,3 → 1,0 → 1,1 → 1,3. Conservá la prioridad de pérdida de datos. Ejecutá tu copia con `python3 ~/ros2_ws/reto/monitor.py` después de cerrar el monitor original.

## 🧑‍🏫 Pauta docente y soluciones de control

| Clase | Qué permite comprobar el aprendizaje |
|---|---|
| 1 | El paquete sigue localizado después de cerrar el proceso. El dominio esperado es 25 y el alcance local vale 1. |
| 2 | La pose continúa en reposo. El mando emite órdenes al usar el teclado. La frecuencia se mide, no se deduce de la imagen. |
| 3 | Una nueva terminal necesita cargar el entorno de instalación propio. El ejecutable pulso apunta al módulo del paquete. |
| 4 | Los períodos 0,5 y 0,2 s corresponden a 2 y 5 Hz nominales. Una secuencia aislada no prueba pérdidas. |
| 5 | Presión periódica por tópico, consulta por servicio, inspección con avance por acción. Un nombre duplicado no crea dos tortugas homónimas. |
| 6 | El reinicio recompone el valor 180. El monitor original deja de recibir porque la ruta cambió. |
| 7 | La oferta reliable satisface ambos pedidos. Best effort solo satisface best effort si las otras políticas coinciden. Un dominio distinto impide el descubrimiento habitual. |
| 8 | Sin rotación se esperan +1 y −1 en X. Con giro positivo de 90°, el desplazamiento inverso se observa aproximadamente como +1 en Y. |
| 9 | La traslación del sensor es (0,10 m, 0 m, 0,07 m). Faltan colisiones, inercias, articulaciones móviles y actuadores para el caso dinámico. |
| 10 | SIN_DATOS → NORMAL → BORDE → NORMAL. Al cerrar la fuente aparece SIN_ACTUALIZACION y se recupera al volver. CONFIG_INVALIDA indica margen fuera del intervalo permitido. |

El monitor usa tiempo monotónico de recepción. Con un plazo de 2 s y revisión cada 0,25 s, la detección nominal ocurre entre 2 y 2,25 s desde la última recepción. La planificación del sistema y la observación agregan demora. Los siete tests verifican la lógica de clasificación. Para evaluar el sistema completo hay que ejecutar el ejercicio con ROS.

### Evaluación sobre 100 puntos

| Evidencia | Puntos | Criterio para el puntaje completo |
|---|---:|---|
| Reproducción y bitácora | 15 | Otro alumno puede repetir el arranque, observar el dominio y cerrar la práctica. |
| Grafo, interfaces y Python | 20 | Identifica dirección y tipos, construye el paquete y contrasta dos frecuencias. |
| Prueba de comunicaciones | 20 | Presenta las cuatro combinaciones QoS, aísla el dominio y explica una ausencia de datos. |
| TF y visualización | 15 | Predice la transformación inversa y verifica el sensor con dos herramientas. |
| Integrador | 30 | Registra transiciones, mide demora, prueba recuperación y justifica límites. |

Asigná la mitad de cada ítem si hay procedimiento reproducible pero falta la interpretación. Si falta evidencia, dejá el ítem pendiente. La extensión de histéresis sirve para profundizar.

## 📚 Anexo A · Las veinte lecturas y sus decisiones de uso

Se comparó el texto extraído de [2025](https://drive.google.com/drive/folders/1_Vp4pV1Ee4URUd9YpLmhABbvCGFwWwyD) y [2024](https://drive.google.com/drive/folders/1GgCu0eZQGXc8UUOUPxzpPSQywWkS6DZG). Los 15 textos compartidos coinciden. Esto no comprueba que las capturas o archivos binarios sean idénticos. Los enlaces requieren el permiso correspondiente de Google Drive.

| Lección y PDF | Edición usada | Qué conviene observar |
|---|---|---|
| [1. ROS 1 y ROS 2](https://drive.google.com/file/d/1_2Ginuj7OMZxLzjxCPboq6EXYBY418fS/view?usp=drivesdk) | 2025 | Diferenciar el grafo de ROS 2 del maestro de ROS 1. |
| [2. Instalación](https://drive.google.com/file/d/1BLXP1HT4_FnjLuRae5xaXPAJhtcTVVCF/view?usp=drivesdk) | 2025 | Sustituir la instalación manual por el Dockerfile existente. Usar xauth y evitar xhost +. |
| [3. Línea de comandos](https://drive.google.com/file/d/1pgBlLS1KRhwipeiPGs9JoW4WO4_zVJmC/view?usp=drivesdk) | 2025 | Probar la CLI sobre los nombres descubiertos. |
| [4. Herramientas](https://drive.google.com/file/d/1NIeGK-TMhOxNfkSwYb73a0dEPKsTPax4/view?usp=drivesdk) | 2025 | Comprobar herramientas instaladas antes de sumar simuladores. |
| [5. Workspace](https://drive.google.com/file/d/1SWpLDvrrcEx4N2-QYnxYg1xzrKoFYs_Y/view?usp=drivesdk) | 2025 | Usar ~/ros2_ws para persistir en el montaje del proyecto en lugar de ~/hiwonder_ws. |
| [6. Paquete](https://drive.google.com/file/d/1avUgsOkzOZ0MMkuWfMEJxFpHD_LrDX7L/view?usp=drivesdk) | 2025 | Seguir la relación entre setup.py y el ejecutable. |
| [7. Nodo](https://drive.google.com/file/d/1Ocaxghq6jwquDXC1H59MxpNCiYtSM9Vr/view?usp=drivesdk) | 2025 | Comparar un bucle bloqueante con un temporizador. |
| [8. Tópico](https://drive.google.com/file/d/1Ol5-Clo3sozCkrdx_TQiRomotBex5WDh/view?usp=drivesdk) | **2024** | Medir el período y seguir el tipo String. |
| [9. Servicio](https://drive.google.com/file/d/1H-FEwQrVvHxJqShtHhvGMo0Tle_o9Nen/view?usp=drivesdk) | 2025 | Probar una suma y una solicitud con argumentos incorrectos. |
| [10. Acción](https://drive.google.com/file/d/1sT4NHL72ea61JT05cmP-zFvhqfHdbhIo/view?usp=drivesdk) | **2024** | Distinguir avance simulado y transferencia real. |
| [11. Interfaces](https://drive.google.com/file/d/1J1nhuWNsTKvLT1vyQyqhkdTajbML2W2S/view?usp=drivesdk) | 2025 | Leer los separadores entre pedido, resultado y avance. |
| [12. Parámetros](https://drive.google.com/file/d/19tLFXoAAgHCWN1WGwmeeDvDh54wtT_3P/view?usp=drivesdk) | 2025 | Diferenciar una escritura del nodo de un reinicio. |
| [13. Comunicación distribuida](https://drive.google.com/file/d/1Plrxw1tRktvQ_B5yPpOZw2-1x3tV7_wg/view?usp=drivesdk) | 2025 | Variar un dominio en un solo proceso. |
| [14. DDS](https://drive.google.com/file/d/1mMSTx3tG3DRUgjfpx2_CXKlTJdoQlzr7/view?usp=drivesdk) | 2025 | Contrastar fiabilidad ofrecida y solicitada. |
| [15. Launch](https://drive.google.com/file/d/1Xyaqf4Xg4aBA5VgjQ-11F4USjhFJ364A/view?usp=drivesdk) | **2024** | Para remapear, lanzar remapping.launch.py. |
| [16. TF2](https://drive.google.com/file/d/1CMhai8Hr6SOc-Z5EKQso5APt1Cnsh8ZQ/view?usp=drivesdk) | **2024** | Invertir una transformación y predecir su signo. |
| [17. URDF](https://drive.google.com/file/d/1EOE2dk9QexjYAq4MHOYUSTGmpqpIF95u/view?usp=drivesdk) | 2025 | Separar geometría visual y propiedades físicas. |
| [18. Gazebo](https://drive.google.com/file/d/11LFlLEqXYE-XFslLvMGNi_dgi3EUCsmv/view?usp=drivesdk) | 2025 | La demo depende de ros_gz_sim_demos. |
| [19. RViz](https://drive.google.com/file/d/1BZie4WRpxf-nKd8v8P91xVWj2_plhdOM/view?usp=drivesdk) | **2024** | Elegir un marco fijo que exista en TF. |
| [20. RQT](https://drive.google.com/file/d/1fgiFtl670Ji6zRBoF5uRjDDTHRmqSj4l/view?usp=drivesdk) | 2025 | Para la primera tortuga usar /turtle1/pose/x, no /turtle/pose/. |

## 🔬 Anexo B · Lectura del código original

Se revisaron 49 archivos de implementación, interfaces, configuración y empaquetado de [ros2_ws 2025](https://drive.google.com/drive/folders/1wDs2HfS-47cMacnCZKAOn3d2Mujwmk_U). Las dos carpetas muestran los mismos diez nombres de paquetes. No se presupone equivalencia de sus implementaciones. Los ejemplos de este curso son propios. Podés hacer las diez clases sin descargar código de terceros.

| Paquete de Drive | Hallazgo al leer el código | Prueba para discutir |
|---|---|---|
| [action_demo](https://drive.google.com/drive/folders/1Jb8QWMk1mwNm3DJOpEKvJHtVCySA3gjI) | El cliente pide 100 unidades. El servidor suma incrementos aleatorios de 1 a 10 y limita el resultado a la meta. | Verificar que el avance termina en 100 %. El ejemplo simula una descarga, sin transferir un archivo. |
| [DDS_qos_demo](https://drive.google.com/drive/folders/1gRKGvfRfy4TSbY5FfnNPW8RvOj_CNmM0) | Ambos extremos usan RELIABLE y profundidad 1 en topic. El publicador comparte nombre con el de topic_demo. | Cerrá topic_demo antes de medir. Cambiá una sola política, como en la clase 7. |
| [demo_interfaces](https://drive.google.com/drive/folders/10hJPIgpYumKe1K7OENT_-eC3_8pvz-K-) | CMakeLists.txt genera Student.msg, AddInts.srv y FileDownload.action. Student incluye nombre, edad y altura. | Comparar los campos de Student con el tipo String que usa realmente topic_demo. |
| [hello_world_demo](https://drive.google.com/drive/folders/1rSdXE62pnrL1tBlQPSMnYjVICDYU67Q2) | hello_world.py escribe cada medio segundo con un bucle y sleep. | ¿Cómo afectaría a otras tareas ejecutadas en el mismo hilo? |
| [launch_demo](https://drive.google.com/drive/folders/1KAO86mTpuchUQx9oonWmd-u7ZApuSvca) | multi_node.launch.py inicia dos ejecutables. remapping.launch.py cambia /topic a topic_pub. | En la práctica de remapeo de la lección 15, ejecutar el segundo archivo en lugar de repetir multi_node. |
| [param_demo](https://drive.google.com/drive/folders/1CHSTCcgI_mt-gmK2koXjRfsgLrJCb0eH) | El temporizador lee my_parameter y vuelve a fijarlo en hiwonder cada segundo. | Tras cambiarlo a world, consultarlo dos segundos después. El valor vuelve al inicial por código. |
| [service_demo](https://drive.google.com/drive/folders/1XiQughWkmW5V63njG6zM9MKs38BPq1SA) | El cliente convierte dos argumentos a enteros y llama a add_two_ints. El servidor importa AddInts de demo_interfaces. | Ejecutar service_server y, en otra terminal, service_client 1 2. Esperar 3. |
| [tf_demo](https://drive.google.com/drive/folders/1G7e9bOH0W93lSlgwbpVXwBOSQ4Nq5Gnx) | El emisor estático ubica home en (6, 11, 0) respecto de world. El seguidor publica en turtle2/cmd_vel. | Verificar con tf2_echo world home. Los scripts importan tf_transformations. Comprobar su disponibilidad. |
| [topic_demo](https://drive.google.com/drive/folders/1INgA3HPhAGA_GQgpkqLYXBuhreXp17ZK) | topic_pub y topic_sub usan String, nombre relativo topic y profundidad 10. El período del publicador es 0,5 s. | Ejecutar ambos y medir /topic. Comparar con la clase 4. |
| [urdf_demo](https://drive.google.com/drive/folders/15WfaFdvK49koy8EQrISuwvLK4oV2wOUw) | rviz_view.launch.py lee simple_demo.urdf. El modelo usa dos uniones fijas. También hay un archivo Xacro. | Editar solo Xacro no cambia lo que abre ese lanzamiento. Identificar el archivo que consume cada proceso. |

### Práctica opcional con los originales autorizados

Copiá únicamente los paquetes que quieras probar desde Drive a `ros2_ws/src`, con cada `package.xml` directamente dentro de la carpeta de su paquete. Evitá duplicar nombres en el workspace. Inspeccioná los scripts antes de ejecutar código externo. No se incluyen los PDF ni los fuentes de Hiwonder en el ZIP.

**Dependencia que conviene corregir en una copia de trabajo.** Los manifiestos de servicio y acción no declaran `demo_interfaces` aunque el código lo importa. En cada `package.xml` agregá `<exec_depend>demo_interfaces</exec_depend>` dentro de `<package>`. Para aislar el problema, construí primero las interfaces. Los siguientes comandos suponen que ya copiaste los tres paquetes.

```bash
cd ~/ros2_ws
colcon list
colcon build --packages-select demo_interfaces
source install/setup.bash
ros2 interface show demo_interfaces/srv/AddInts
ros2 interface show demo_interfaces/action/FileDownload
colcon build --packages-select service_demo action_demo
source install/setup.bash
ros2 run service_demo service_server
```

En otra terminal de aula ejecutá `source ~/ros2_ws/install/setup.bash` y luego `ros2 run service_demo service_client 1 2`. Para la acción, usá `ros2 run action_demo action_server` y `ros2 run action_demo action_client` en terminales separadas con ese mismo entorno cargado. Estos pasos provienen de la inspección estática. No se ejecutaron los paquetes del fabricante.

### Del simulador al robot

Cuando pases a hardware, empezá con una hoja de correspondencia entre el simulador y el robot. Para cada dato registrá nombre real, tipo, unidad, frecuencia, marco de referencia y quién publica. Confirmá primero la recepción de telemetría. El entorno de aula está limitado a la PC, y los nombres de TurtleSim no definen la interfaz del robot real. La comunicación entre equipos y el control de motores quedan fuera de esta práctica.

