"""Leé RGB y avisá solo cuando cambia el color bajo la tortuga."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Color


class LectorColor(Node):
    def __init__(self):
        super().__init__('lector_color')
        self.anterior = None
        self.create_subscription(Color, '/turtle1/color_sensor', self.recibir, 1)

    def recibir(self, muestra):
        rgb = (muestra.r, muestra.g, muestra.b)
        if rgb != self.anterior:
            print('RGB:', rgb)
            self.anterior = rgb


rclpy.init()
nodo = LectorColor()
try:
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
