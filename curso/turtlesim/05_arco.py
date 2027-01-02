"""Publicá periódicamente durante dos segundos. Solo para TurtleSim."""
import time

import rclpy
from geometry_msgs.msg import Twist


def recorrer(salida, velocidad, giro, segundos):
    orden = Twist()
    orden.linear.x = velocidad
    orden.angular.z = giro
    fin = time.monotonic() + segundos
    while time.monotonic() < fin:
        salida.publish(orden)
        time.sleep(0.05)
    salida.publish(Twist())  # Frenar al terminar el tramo.


rclpy.init()
nodo = rclpy.create_node('trayectoria')
salida = nodo.create_publisher(Twist, '/turtle1/cmd_vel', 1)
try:
    for intento in range(100):
        if salida.get_subscription_count() > 0:
            recorrer(salida, velocidad=1.0, giro=1.0, segundos=2.0)
            break
        time.sleep(0.05)
    else:
        print('Sin suscriptores. Revisá make sim.')
finally:
    if rclpy.ok():
        salida.publish(Twist())
    nodo.destroy_node()
    rclpy.try_shutdown()
