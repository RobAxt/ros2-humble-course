"""Informar cambios de color y, en paralelo, cada décima lectura."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Color


class LectorColor(Node):
    def __init__(self):
        super().__init__('lector_color')
        self.anterior = None
        self.contador = 0
        self.create_subscription(Color, '/turtle1/color_sensor', self.recibir, 1)

    def recibir(self, muestra):
        self.contador += 1
        rgb = (muestra.r, muestra.g, muestra.b)
        if rgb != self.anterior:
            print('RGB:', rgb)
            self.anterior = rgb
        if self.contador % 10 == 0:
            print(f'Muestra {self.contador}: {rgb}')


if __name__ == '__main__':
    rclpy.init()
    nodo = LectorColor()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()
