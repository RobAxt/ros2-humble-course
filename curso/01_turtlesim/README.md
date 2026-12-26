# Python con ROS 2 y TurtleSim

Empezá por las [clases 1 y 2](../../docs/CURSO.md). Antes de escribir código, identificá quién publica en cada tópico y qué cambia cuando apretás ↑. En la PC abrí `make sim` y, en otra terminal, `make aula`. Conservá una tercera para observar mensajes con otra aula.

## Prepará tu copia editable

En el aula, ejecutá estas órdenes una vez. La opción -n evita sobrescribir ejercicios propios. Git puede incluir tus cambios en src.

```bash
mkdir -p ~/ros2_ws/src/fundamentos_python
cp -n ~/curso/01_turtlesim/*.py ~/ros2_ws/src/fundamentos_python/
cd ~/ros2_ws/src/fundamentos_python
cat 01_movimiento.py
python3 01_movimiento.py
```

Al abrir otra aula repetí solo el cd. Estos scripts se ejecutan directamente con Python. Más adelante vas a convertir un script en un paquete instalable. Podés editar desde la PC o con vim dentro del aula.

## 1. Construir una orden

Primero ejecutá `ros2 interface show geometry_msgs/msg/Twist`. Identificá los dos vectores en la salida. Leé el archivo de arriba de abajo.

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

Cerrá el mando. En otra aula ejecutá `ros2 topic echo /turtle1/cmd_vel`. Volvé a tu copia y ejecutá `python3 02_publicar.py`. Compará el objeto impreso, el mensaje recibido y el movimiento. El observador también cuenta como suscriptor. Comprobá con `ros2 node info /turtlesim` que el simulador esté presente.

- `import rclpy` carga la biblioteca de ROS 2 para Python. `rclpy.init()` inicia la comunicación.
- `create_node` crea el nodo. `create_publisher` elige tipo, tópico y profundidad del historial. El 10 no fija la frecuencia.
- `while` repite el bloque sangrado mientras se cumple la condición. Aquí da tiempo al descubrimiento. `if` decide si ya puede enviar.
- `salida.publish(mensaje)` transmite una muestra. `finally` ejecuta la limpieza al salir del bloque.

**Reto.** Modificá el segundo archivo para girar sin avanzar. Medí x, y y theta antes y después. La orden expresa velocidad. TurtleSim deja de aplicarla tras aproximadamente un segundo sin recibir otra.

## 3. Recibir posiciones

Ejecutá `python3 03_pose.py`. Usá `make mando` en otra terminal. `def mostrar(pose)` define una función que ROS llama al recibir cada Pose. `spin` atiende esos eventos. La f delante de las comillas inserta valores y .3f muestra tres decimales. Añadí pose.linear_velocity a la impresión. Compará reposo, avance y giro. Salí con Ctrl+C.

## 4. Leer color y conservar estado

Ejecutá `python3 04_color.py`. Una clase agrupa datos y funciones. `self.anterior` recuerda el color de la llamada anterior. `None` indica que todavía no llegó una muestra. Con el mando cruzá un trazo ya dibujado. Compará con `ros2 topic hz /turtle1/color_sensor`. ¿Por qué el programa puede estar en silencio mientras siguen llegando muestras? Cerrá el mando.

## 5. Dibujar un arco

Con espacio libre alrededor de la tortuga ejecutá `python3 05_arco.py`. La función recorrer recibe velocidad, giro y duración. El bucle repite la orden aproximadamente cada 50 ms. En la segunda aula observá `ros2 topic echo /turtle1/cmd_vel`. Identificá la orden final de frenado. Predecí el radio con R = |v/ω| para giro distinto de cero. Invertí el signo del giro. ¿Cambia el radio o el sentido?

## 6. De posición a distancia

Ejecutá `python3 06_distancia.py`. El mismo nodo recibe Pose y publica Float32. El temporizador despierta cada 0,2 s. En otra aula medí `ros2 topic hz /curso/distancia` y después `ros2 topic echo /curso/distancia`. Con el teclado acercate al punto (8, 5). Cerrá TurtleSim y observá qué sucede con las publicaciones. El programa descarta datos sin actualizar durante más de medio segundo según su reloj local.

Después de las prácticas, seguí con la [clase 3](../../docs/CURSO.md) o volvé al [índice](../README.md).
