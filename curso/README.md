# Mapa de recursos del curso

Seguí el [índice de clases](../docs/CURSO.md) en orden desde la [Clase 00](../docs/clases/00.md). Acá los ejemplos se agrupan por tema. Si llegaste a la **Clase 04**, buscá [pulso.py](telemetria/pulso.py). Vas a darle un nombre ejecutable dentro de tu propio paquete. Guardá los sensores y los experimentos de QoS para más adelante.

Desde la raíz del proyecto en la PC ves `curso/`. En el aula esa misma carpeta se lee en `/curso` o `~/curso`. Para editar, hacé la copia que indica cada clase en `~/ros2_ws/practicas`. En la PC la encontrás en `ros2_ws/practicas`. Ahí también hay ejercicios publicados. Las guías de [01 · entorno](../ros2_ws/practicas/01/README.md), [02 · mensajes](../ros2_ws/practicas/02/README.md) y [03 · originales del alumno para comparar después del intento](../ros2_ws/practicas/03/README.md) te ayudan a distinguirlos de tu trabajo.

En 03, el bloque de [preparación](../docs/clases/03.md#inicio03) usa `mktemp` para crear `mi03.XXXXXX` con seis caracteres únicos. Guardá la ruta que imprime `pwd`. Para retomar en otra terminal del aula, escribí `cd` seguido de esa ruta. Si repetís la preparación, vas a empezar otro ensayo.

## ¿Qué necesito hoy?

| Clase | Tema | Recurso principal |
|---|---|---|
| [00 · ¿Cómo sabemos que un robot se movió?](../docs/clases/00.md) | Orden y evidencia | El desafío de los tres metros en la propia clase |
| [01 · Un entorno reproducible](../docs/clases/01.md) | Laboratorio reproducible | [Entorno](../docs/entorno.md) y [práctica 01](../ros2_ws/practicas/01/README.md) |
| [02 · Leer el grafo y descubrir quién mueve la tortuga](../docs/clases/02.md) | Publicadores y lectores | [Lector de pose](turtlesim/03_pose.py) |
| [03 · Tu primer nodo · De imprimir una orden a cerrar el lazo](../docs/clases/03.md) | Nodos y realimentación | [Guía de TurtleSim](turtlesim/README.md) |
| [04 · Del script al paquete](../docs/clases/04.md) | Paquetes Python | [pulso.py](telemetria/pulso.py) y [setup.py de avances](../ros2_ws/src/avances/setup.py) |
| [05 · Tiempo y estado](../docs/clases/05.md) | Temporizadores | [Distancia](turtlesim/06_distancia.py) |
| [06 · Elegir una interfaz](../docs/clases/06.md) | Tipos de datos | [Medida.msg](../ros2_ws/src/curso_interfaces/msg/Medida.msg) y [sensor](telemetria/medida.py) |
| [07 · Dos sensores](../docs/clases/07.md) | Parámetros y nombres | [Lanzamiento doble](telemetria/dos.launch.py) |
| [08 · Descubrimiento y calidad de servicio](../docs/clases/08.md) | QoS y lectores tardíos | [Historia](telemetria/historia.py) |
| [09 · Registrar y reproducir](../docs/clases/09.md) | rosbag2 | `ros2 bag record`, `info` y `play` en la guía |
| [10 · Marcos y tiempo](../docs/clases/10.md) | Transformaciones TF2 | `static_transform_publisher` y `tf2_echo` del paquete `tf2_ros` |
| [11 · Del dibujo al modelo](../docs/clases/11.md) | Geometría parametrizada | [Xacro](modelo/modelo.xacro) |
| [12 · Ver y simular](../docs/clases/12.md) | RViz2 y simulación | [Lanzador del modelo](modelo/modelo.launch.py) |
| [13 · Control de posición sobre X](../docs/clases/13.md) | Tiempo frente a realimentación | [Comparación en TurtleSim](control_x/comparar.py) |
| [14 · Llegar y detectar fallos](../docs/clases/14.md) | Supervisión y recorrido | [Contrato del integrador](integrador/README.md) y [plantilla](plantillas/ley.py) |

## ¿Para qué sirve cada archivo?

**Ejecución** indica un programa que podés correr. **Adaptación** significa editar una copia. Un **auxiliar** se importa desde otro archivo. Las **pruebas** comprueban comportamientos. Reservá las **soluciones** para contrastar después de tu intento.

### turtlesim/ · [Guía de los ejemplos](turtlesim/README.md)

`/curso/turtlesim` reúne ejemplos. Cuando escribís `ros2 run turtlesim turtlesim_node`, el primer nombre identifica el paquete instalado en Humble.

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [01_movimiento.py](turtlesim/01_movimiento.py) | 03 | Construir e imprimir un Twist | Ejecución |
| [02_publicar.py](turtlesim/02_publicar.py) | 03 | Buscar lectores y enviar una orden | Ejecución y adaptación |
| [03_pose.py](turtlesim/03_pose.py) | 02, 03, 06 | Leer el rumbo, estudiar el callback y adaptar el lector a Medida | Ejecución y adaptación |
| [04_color.py](turtlesim/04_color.py) | 03 | Detectar cambios RGB | Adaptación |
| [05_arco.py](turtlesim/05_arco.py) | 05 | Combinar avance y giro | Ejecución |
| [06_distancia.py](turtlesim/06_distancia.py) | 05 | Publicar distancia con un temporizador | Adaptación |
| [06_multinodo.py](turtlesim/06_multinodo.py) | 03 | Original del alumno, atender al sensor antes de pedir Enter | Ampliación opcional |
| [07_frecuencia.py](turtlesim/07_frecuencia.py) | 05 | Comparar giros a 5 y 10 Hz | Ejecución |

#### turtlesim/referencias03/ · Variantes didácticas independientes de los originales del alumno

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [03_pose_OOP.py](turtlesim/referencias03/03_pose_OOP.py) | 03 | Contar callbacks y mostrar cada quinta pose | Solución tras el intento |
| [04_color.py](turtlesim/referencias03/04_color.py) | 03 | Combinar cambios con un aviso cada diez muestras | Solución tras el intento |
| [06_multinodo.py](turtlesim/referencias03/06_multinodo.py) | 03 | Comparar espera de teclado y `--spin` | Ejecución |
| [08_control_distancia.py](turtlesim/referencias03/08_control_distancia.py) | 03 | Avanzar una unidad usando la pose | Solución tras el intento |

### telemetria/ · Del paquete a los sensores

En 04 mirá cómo [avances](../ros2_ws/src/avances/setup.py) registra sus ejecutables. Para tu paquete, desde `~/ros2_ws/practicas/ws/src`, después de crear `pulso_aula`, usá `cp -n /curso/telemetria/pulso.py pulso_aula/pulso_aula/`. En 06 compilás [curso_interfaces](../ros2_ws/src/curso_interfaces/CMakeLists.txt) para usar Medida. En 07 mantené juntos el lanzador, el YAML y el sensor. El lanzador ejecuta dos veces el mismo programa con el mismo archivo de parámetros y separa las lecturas en `/este/distancia` y `/oeste/distancia`.

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [pulso.py](telemetria/pulso.py) | 04, 08 | Empaquetar el latido y luego cambiar la fiabilidad | Adaptación |
| [medida.py](telemetria/medida.py) | 06, 07 | Publicar una lectura sintética | Ejecución directa o desde launch |
| [sensor.yaml](telemetria/sensor.yaml) | 07 | Fijar el parámetro valor | Configuración |
| [dos.launch.py](telemetria/dos.launch.py) | 07 | Iniciar ambos sensores y renombrar el tópico | Ejecución con launch |
| [historia.py](telemetria/historia.py) | 08 | Observar qué recibe un lector tardío | Ejecución |

### modelo/ · De los marcos a la visualización

En 09 y 10 alcanzan los comandos de las guías. Los marcos de 10 te preparan para interpretar el modelo. En 12 el demo de Gazebo pertenece al paquete externo `ros_gz_sim_demos`.

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [modelo.xacro](modelo/modelo.xacro) | 11 | Variar la geometría y generar URDF | Ejecución con Xacro |
| [modelo.urdf](modelo/modelo.urdf) | 12 | Describir el robot que carga el lanzador | Adaptación |
| [modelo.launch.py](modelo/modelo.launch.py) | 12 | Leer el URDF vecino y abrir robot_state_publisher y RViz2 | Ejecución con launch |

### control_x/ · Comparación en simulación

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [comparar.py](control_x/comparar.py) | 13 | Ensayar las estrategias con TurtleSim | Ejecución y adaptación |
| [eje.py](control_x/eje.py) | 13 | Calcular la velocidad y revisar condiciones | Auxiliar importado por comparar |
| [test_eje.py](control_x/test_eje.py) | 13 | Verificar la ley sobre X | Prueba con `make pruebas` |

### supervision/ · Vigilar la pose

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [monitor.py](supervision/monitor.py) | 14 | Publicar el estado del supervisor | Ejecución con `make monitor` |
| [estado.py](supervision/estado.py) | 14 | Evaluar silencio, datos inválidos y bordes | Auxiliar importado por monitor |
| [test_estado.py](supervision/test_estado.py) | 14 | Comprobar los estados | Prueba con `make pruebas` |

### integrador/ · [Contrato y banco de pruebas](integrador/README.md)

En la PC, `make integrador` arranca el controlador de referencia. Para evaluar tu trabajo seguí la [Clase 14](../docs/clases/14.md). En el aula prepará tus copias una vez.

```bash
mkdir -p ~/ros2_ws/practicas/final
cd ~/ros2_ws/practicas/final
cp -n /curso/integrador/{control,ensayo,test_ley}.py .
cp -n /curso/plantillas/ley.py .
```

`cp -n` conserva lo que ya exista. Si necesitás empezar de nuevo, elegí otra carpeta vacía. Completá tu `ley.py` y ejecutá ahí `python3 test_ley.py`. Usá `python3 control.py` para tu recorrido sin otro controlador activo. Para el banco, desde la consola aislada del contrato ejecutá `python3 ~/ros2_ws/practicas/final/ensayo.py` ajustando la ruta si cambiaste de carpeta.

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [control.py](integrador/control.py) | 14 | Conectar la pose y las órdenes con la ley vecina | Ejecución |
| [ley.py](integrador/ley.py) | 14 | Comparar la ley completa que importa control | Solución tras el intento |
| [ensayo.py](integrador/ensayo.py) | 14 | Probar fallas y recorrido con el supervisor | Prueba aislada |
| [graficar.py](integrador/graficar.py) | 14 | Graficar el CSV de un viaje | Ejecución |
| [test_ley.py](integrador/test_ley.py) | 14 | Evaluar la ley local o la referencia con `make pruebas` | Prueba |
| [test_grafica.py](integrador/test_grafica.py) | 14 | Comprobar la salida gráfica | Prueba independiente |

### plantillas/ · Puntos de partida

| Archivo | Clase | Propósito | Uso |
|---|---|---|---|
| [bitacora.md](plantillas/bitacora.md) | 00–14 | Registrar predicciones y resultados | Plantilla transversal |
| [ley.py](plantillas/ley.py) | 14 | Completar tu propio cálculo | Plantilla editable en la copia |

En el aula podés empezar tu registro con `cp -n ~/curso/plantillas/bitacora.md ~/ros2_ws/bitacora.md`.

### anexos/instrumentacion/ · [Guía de ampliación opcional](anexos/instrumentacion/README.md)

Estas asociaciones son sugerencias para practicar Python cuando te sirva volver sobre una idea. Podés avanzar sin completar el anexo.

| Archivo | Clase sugerida | Propósito | Uso opcional |
|---|---|---|---|
| [01_velocidad.py](anexos/instrumentacion/01_velocidad.py) | 00 | Convertir vueltas y tiempo a RPM | Ejecución |
| [02_limites.py](anexos/instrumentacion/02_limites.py) | 00 | Explorar un umbral | Adaptación |
| [03_integracion.py](anexos/instrumentacion/03_integracion.py) | 00 | Acumular desplazamiento por pasos | Ejecución |
| [04_cinematica.py](anexos/instrumentacion/04_cinematica.py) | 00, 05 | Relacionar posición y rumbo | Adaptación |
| [05_muestras.py](anexos/instrumentacion/05_muestras.py) | 05 | Promediar mediciones | Adaptación |
| [06_motor.py](anexos/instrumentacion/06_motor.py) | 05, 13 | Separar el estado de dos motores | Ejecución |
| [07_control.py](anexos/instrumentacion/07_control.py) | 13 | Probar la corrección proporcional | Ejecución |
| [regulador.py](anexos/instrumentacion/regulador.py) | 13 | Limitar la corrección | Auxiliar importado por 07_control |
| [08_fallas.py](anexos/instrumentacion/08_fallas.py) | 14 | Distinguir cero y dato inválido | Ejecución |
| [09_temporizador.py](anexos/instrumentacion/09_temporizador.py) | 05 | Comparar instante previsto y real | Ejecución |
| [10_telemetria.py](anexos/instrumentacion/10_telemetria.py) | 05, 07 | Publicar RPM con un temporizador | Ejecución en ROS 2 |
