"""Equivalente a ros2 topic pub --once. Solo para TurtleSim."""
import time

import rclpy
from geometry_msgs.msg import Twist

rclpy.init()
nodo = rclpy.create_node('primera_orden')
salida = nodo.create_publisher(Twist, '/turtle1/cmd_vel', 10)

mensaje = Twist()
#mensaje.linear.x = 1.0
mensaje.linear.x = 0.4
mensaje.angular.z = 0.0

# El descubrimiento lleva tiempo. Esperamos hasta cinco segundos.
try:
    limite = time.monotonic() + 5
    while salida.get_subscription_count() == 0 and time.monotonic() < limite:
        time.sleep(0.05)

    if salida.get_subscription_count() > 0:
        salida.publish(mensaje)
        print('Orden publicada:', mensaje)
        time.sleep(0.2)  # Dejá tiempo para transmitir antes de salir.
    else:
        print('Sin suscriptores. Comprobá make sim y el dominio del aula.')
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
