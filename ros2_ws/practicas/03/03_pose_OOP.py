"""Cada mensaje de pose dispara una llamada a mostrar."""
import rclpy
from rclpy.node import Node
from rclpy.executors import ExternalShutdownException
from turtlesim.msg import Pose


class LectorPose(Node):
    def __init__(self):
        super().__init__('lector_pose')
        self.contador = 0
        self.create_subscription(Pose, '/turtle1/pose', self.recibir, 1)

    def recibir(self, muestra):
        pose = (muestra.x, muestra.y, muestra.theta)
        self.contador += 1
        if self.contador % 5 == 0:
            print(f'Muestra {self.contador}. Pose:', pose)

rclpy.init()
nodo = LectorPose()
try:
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()

