"""Leé RGB y avisá solo cuando cambia el color bajo la tortuga."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Color




class LectorColor(Node):
    def __init__(self):
        super().__init__('lector_color')
        self.contador = 0
        self.anterior = None
        self.create_subscription(Color, '/turtle1/color_sensor', self.recibir, 1)

    def recibir(self, muestra):
        rgb = (muestra.r, muestra.g, muestra.b)
        self.contador += 1
        if rgb != self.anterior:
            print('RBE RGB:', rgb)
            self.anterior = rgb
#        if self.contador >= 10:
#            print('Se recibieron 10 muestras. RGB:', rgb)
#            self.contador = 0
        if self.contador % 10 == 0:
            print(f'Muestra {self.contador}. RGB:', rgb)

rclpy.init()
nodo = LectorColor()
try:
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
