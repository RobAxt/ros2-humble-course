"""Publicá a 5 Hz la distancia de la tortuga al punto (8, 5)."""
import math
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Float32
from turtlesim.msg import Pose


class Medidor(Node):
    def __init__(self):
        super().__init__('medidor')
        self.ultima = None
        self.salida = self.create_publisher(Float32, '/curso/distancia', 1)
        self.create_subscription(Pose, '/turtle1/pose', self.recibir, 1)
        self.create_timer(0.2, self.informar)

    def recibir(self, pose):
        self.distancia = math.hypot(8.0 - pose.x, 5.0 - pose.y)
        self.ultima = time.monotonic()

    def informar(self):
        if self.ultima is None or time.monotonic() - self.ultima > 0.5:
            return
        self.salida.publish(Float32(data=self.distancia))


rclpy.init()
nodo = Medidor()
try:
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
