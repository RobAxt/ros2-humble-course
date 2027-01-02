# 03 · ¿Qué cambió entre una orden y el viaje que observaste?

Estos diez programas conservan los ejercicios originales del alumno. Si estás empezando la [Clase 03](../../../docs/clases/03.md), prepará primero tu carpeta de ensayo con las cuatro plantillas. Volvé después de tu intento. Las [soluciones de referencia](../../../docs/soluciones.md#sol03) son independientes y algunas parten de otras condiciones.

Con el servicio iniciado, abrí `make aula` desde la raíz del proyecto en la PC y en el contenedor entrá con `cd ~/ros2_ws/practicas/03`. Ejecutá un ejemplo por vez. Cuando haga falta TurtleSim, dejá `make sim` activo en otra terminal de la PC. Usá otra sesión del aula para las consultas ROS 2. Terminá los lectores con Ctrl+C. Reservá las órdenes de movimiento para el simulador aislado, con espacio libre y sin otros mandos.

## Prácticas fundamentales · De imprimir a observar

| Ejercicio | Qué probamos | Qué deberías observar |
|---|---|---|
| [01_movimiento.py](01_movimiento.py) | Sin simulador, `python3 01_movimiento.py` construye un `Twist`. | Aparecen avance 1,0 y giro cero. Imprimir los campos todavía deja la orden dentro de Python. |
| [02_publicar.py](02_publicar.py) | Con TurtleSim, abrí `ros2 topic echo /turtle1/cmd_vel` y ejecutá `python3 02_publicar.py` para seguir una publicación. | Buscá un avance de 0,4. Sin lectores descubiertos en unos cinco segundos avisa y sale. El propio observador cuenta como lector. |
| [03_pose_OOP.py](03_pose_OOP.py) | Con TurtleSim, `python3 03_pose_OOP.py` guarda en un nodo el contador de callbacks de pose. | Aun en reposo aparecen las muestras 5, 10, 15… El contador mide llamadas atendidas. |
| [04_color.py](04_color.py) | Con TurtleSim, `python3 04_color.py` compara el RGB actual con el anterior. | Informa la primera lectura, cada cambio y cada décima muestra. Si coinciden cambio y décima, vas a ver dos líneas. |

## Profundización · ¿Quién atiende los mensajes?

- [03_pose.py](03_pose.py). Con TurtleSim ejecutá `python3 03_pose.py` y mové la tortuga con `make mando` desde la PC. Esta variante del lector de clase espera 0,1 s en cada callback y admite hasta 1000 muestras en el historial. Podés ver posiciones atrasadas aun después de soltar la tecla. El tiempo impreso corresponde al procesamiento.
- [05_multinodo.py](05_multinodo.py). Sin simulador ejecutá `python3 05_multinodo.py` y consultá `ros2 node list` desde otra sesión. Un PID reúne sensor, controlador y supervisor. Solo el sensor entra en `spin`. Al interrumpirlo con Ctrl+C, pulsá Enter si aparece el aviso. El [original de curso](../../../curso/01_turtlesim/06_multinodo.py) contiene el mismo experimento. La [variante didáctica](../../../curso/01_turtlesim/referencias03/06_multinodo.py) permite elegir entre esperar y atender callbacks.

## Desafío · ¿Llegamos una unidad más allá?

Con TurtleSim recién iniciado, rumbo cero y margen hacia la derecha, ejecutá `python3 08_control_distancia.py`. El [controlador original](08_control_distancia.py) toma la primera x como origen y publica avance a 1,0 hasta alcanzar o cruzar la meta. En la Clase 03 ensayamos a 0,5. ¿Cómo cambia el error final?

Esperá el resumen y contrastá el estado DETENIDO con `ros2 topic echo /turtle1/pose` antes de cortar con Ctrl+C. El programa solicita velocidad cero una vez. Si deja de recibir poses, tampoco puede decidir cuándo frenar.

## Puente a la [Clase 05](../../../docs/clases/05.md) · Del callback al tiempo

Estos ejercicios opcionales requieren TurtleSim. Retoman el publicador y el suscriptor de la Clase 03 para separar el ritmo de entrada del de salida.

| Ejercicio | Qué probamos | Qué deberías observar |
|---|---|---|
| [05_arco.py](05_arco.py) | `python3 05_arco.py` repite un `Twist` con avance y giro durante dos segundos. | Con lector y espacio libre, la tortuga describe un arco. Al final se publica cero. |
| [06_distancia.py](06_distancia.py) | `python3 06_distancia.py` calcula la distancia al punto (8, 5). Consultá `ros2 topic hz /curso/distancia`. | El temporizador apunta a 5 Hz y deja de publicar si pasan más de 0,5 s sin atender una pose. |
| [07_frecuencia.py](07_frecuencia.py) | Con `ros2 topic hz /turtle1/cmd_vel` activo probá `python3 07_frecuencia.py 5` y luego `python3 07_frecuencia.py 10`. Reiniciá la consulta entre pruebas. | En ambos casos gira a 0,3 rad/s durante unos 20 s y pide detenerse. Cambia la tasa nominal de órdenes, de 5 a 10 Hz. |
