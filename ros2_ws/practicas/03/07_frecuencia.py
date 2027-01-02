"""Orden de giro acotada, sin traslación. Usar solo en TurtleSim."""
from argparse import ArgumentParser
from time import monotonic

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException

parser = ArgumentParser()
parser.add_argument('hz', type=int, choices=[5, 10])
args = parser.parse_args()
rclpy.init()
nodo = rclpy.create_node('giro_periodico')
salida = nodo.create_publisher(Twist, '/turtle1/cmd_vel', 1)
giro = Twist()
giro.angular.z = 0.3
fin = monotonic() + 20.0


def enviar():
    if monotonic() < fin:
        salida.publish(giro)


nodo.create_timer(1.0 / args.hz, enviar)
try:
    while monotonic() < fin:
        rclpy.spin_once(nodo, timeout_sec=0.1)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    if rclpy.ok():
        salida.publish(Twist())
    nodo.destroy_node()
    rclpy.try_shutdown()
