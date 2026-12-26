"""Observador de TurtleSim. Solo lee pose y publica estados, nunca movimiento."""
from time import monotonic
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String
from turtlesim.msg import Pose
from estado import evaluar


class Monitor(Node):
    def __init__(self):
        super().__init__('supervisor')
        self.declare_parameter('margen', 1.0)
        self.ultima = None
        self.x = self.y = 0.0
        self.anterior = None
        self.create_subscription(Pose, '/turtle1/pose', self.recibir, 10)
        self.salida = self.create_publisher(String, '/curso/estado', 10)
        self.create_timer(0.25, self.actualizar)

    def recibir(self, pose):
        self.x, self.y = pose.x, pose.y
        self.ultima = monotonic()

    def actualizar(self):
        margen = self.get_parameter('margen').value
        if 0 <= margen < 5.5:
            estado = evaluar(monotonic(), self.ultima, self.x, self.y, margen)
        else:
            estado = 'CONFIG_INVALIDA'
        self.salida.publish(String(data=estado))
        if estado != self.anterior:
            self.get_logger().info(f'{estado} (x={self.x:.2f}, y={self.y:.2f})')
            self.anterior = estado


def main():
    rclpy.init()
    nodo = Monitor()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
