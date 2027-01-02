# Lectura de los scripts de TurtleSim

Seguí el [índice del curso](../../docs/CURSO.md) desde la [clase 00](../../docs/clases/00.md). Esta ficha explica los archivos que usan las clases 02, 03 y 05.

Para los scripts 01 a 04, prepará la copia editable de la [clase 03](../../docs/clases/03.md). Guardá la ruta que imprime `pwd` y editá en el host la misma carpeta con prefijo `mi03.` dentro de `ros2_ws/practicas`. Los originales de esta carpeta se leen desde `/curso/01_turtlesim`. Copiá solo los cuatro indicados por la clase.

Para 03, 🐳 Programas (C) ejecuta los scripts y 🐳 Observador (E) escucha antes de publicar. 🐳 Consultas (A) queda libre para contrastar el grafo. B mantiene el simulador cuando corresponde. Con escritorio, las órdenes de Make se escriben en el host. En consola seguí las alternativas de la clase.

El [multinodo original](06_multinodo.py) coincide con `05_multinodo.py` de los [ejercicios del alumno](../../ros2_ws/practicas/03/README.md). Atiende al sensor antes de pedir Enter.

La subcarpeta `referencias03` contiene versiones didácticas independientes. [Tres nodos](referencias03/06_multinodo.py) compara la espera de teclado y `--spin`. Para contrastar las variantes de pose, color y control después de tu intento, consultá [las soluciones](../../docs/soluciones.md#sol03). El desafío no se copia durante la preparación.

## 1. Construir una orden

Primero ejecutá `ros2 interface show geometry_msgs/msg/Twist`. Identificá los dos vectores en la salida. Leé el archivo de arriba abajo.

| Instrucción | Qué hace |
|---|---|
| `from geometry_msgs.msg import Twist` | Trae la clase que describe el mensaje que viste en la terminal. |
| `velocidad = 1.0` | Asocia el nombre velocidad a un número decimal. El punto se usa como separador decimal en el código. |
| `mensaje = Twist()` | Crea un objeto con los seis componentes en cero. |
| `mensaje.linear.x = velocidad` | El punto permite acceder a campos de un objeto. Asigna la velocidad de avance. |
| `mensaje.angular.z = giro` | Asigna la velocidad de giro en radianes por segundo. |
| `print(mensaje)` | Muestra el objeto en la terminal. |

**Predicción.** Cambiá velocidad a 0.0 y giro a 1.0. ¿Qué campos se modifican? ¿Se mueve la tortuga? Revisá si el programa tiene alguna llamada que publique.

## 2. Enviar la misma orden que con ros2 topic pub

Cerrá el mando. En otra aula ejecutá `ros2 topic echo /turtle1/cmd_vel geometry_msgs/msg/Twist`. Volvé a tu copia y ejecutá `python3 02_publicar.py`. Compará el objeto impreso, el mensaje recibido y el movimiento. El observador también cuenta como suscriptor. Comprobá con `ros2 node info /turtlesim` que el simulador esté presente.

- `import rclpy` carga la biblioteca de ROS 2 para Python. `rclpy.init()` inicia la comunicación.
- `create_node` crea el nodo. `create_publisher` elige tipo, tópico y profundidad del historial. El 10 no fija la frecuencia.
- `while` repite el bloque sangrado mientras se cumple la condición. Aquí da tiempo al descubrimiento. `if` decide si ya puede enviar.
- `salida.publish(mensaje)` transmite una muestra. `finally` ejecuta la limpieza al salir del bloque.

**Reto.** Modificá el segundo archivo para girar sin avanzar. Medí x, y y theta antes y después. La orden expresa velocidad. TurtleSim deja de aplicarla tras aproximadamente un segundo sin recibir otra.

## 3. Recibir posiciones

Ejecutá `python3 03_pose.py`. Si querés usar `make mando` desde el host en C, ejecutá el lector en otra sesión del aula. `def mostrar(pose)` define una función que ROS llama al recibir cada Pose. `spin` atiende esos eventos. La f delante de las comillas inserta valores y .3f muestra tres decimales. Añadí pose.linear_velocity a la impresión. Compará reposo, avance y giro. Salí con Ctrl+C.

## 4. Leer color y conservar estado

Ejecutá `python3 04_color.py`. Una clase agrupa datos y funciones. `self.anterior` recuerda el color de la llamada anterior. `None` indica que todavía no llegó una muestra. Con el mando cruzá un trazo ya dibujado. Compará con `ros2 topic hz /turtle1/color_sensor`. ¿Por qué el programa puede estar en silencio mientras siguen llegando muestras? Cerrá el mando. En tu variante imprimí además cada décima lectura sin quitar el aviso por cambio.

Para los scripts siguientes, cambiá a `~/ros2_ws/practicas/tiempo` después de preparar la copia de la [clase 05](../../docs/clases/05.md).

## 5. Dibujar un arco

Con espacio libre alrededor de la tortuga ejecutá `python3 05_arco.py`. La función recorrer recibe velocidad, giro y duración. El bucle repite la orden aproximadamente cada 50 ms. En la segunda aula observá `ros2 topic echo /turtle1/cmd_vel`. Identificá la orden final de frenado. Predecí el radio con R = |v/ω| para giro distinto de cero. Invertí el signo del giro. ¿Cambia el radio o el sentido?

## 6. De posición a distancia

Ejecutá `python3 06_distancia.py`. El mismo nodo recibe Pose y publica Float32. El temporizador despierta cada 0,2 s. En otra aula medí `ros2 topic hz /curso/distancia` y después `ros2 topic echo /curso/distancia`. Con el teclado acercate al punto (8, 5). Cerrá TurtleSim y observá qué sucede con las publicaciones. El programa descarta datos sin actualizar durante más de medio segundo según su reloj local.

## 7. Comparar frecuencias

Usá 07_frecuencia.py según la [clase 05](../../docs/clases/05.md). El argumento fija cuántas órdenes se envían por segundo. La velocidad de giro se mantiene en 0,3 rad/s.

[Volver al índice de clases](../../docs/CURSO.md)
