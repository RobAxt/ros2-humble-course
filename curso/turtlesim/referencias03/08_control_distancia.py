"""Recorrer una unidad hacia +X. Solo TurtleSim aislado, con rumbo cero."""
import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Pose


class ControlDistancia(Node):
    def __init__(self):
        super().__init__('control_distancia')
        self.x_inicial = None
        self.x_objetivo = None
        self.detenido = False
        self.salida = self.create_publisher(Twist, '/turtle1/cmd_vel', 1)
        self.create_subscription(Pose, '/turtle1/pose', self.recibir, 1)

    def publicar(self, velocidad):
        orden = Twist()
        orden.linear.x = velocidad
        self.salida.publish(orden)

    def recibir(self, pose):
        if self.detenido:
            return
        if self.x_inicial is None:
            self.x_inicial = pose.x
            self.x_objetivo = self.x_inicial + 1.0

        error = self.x_objetivo - pose.x
        if error > 0:
            self.publicar(0.5)
            return

        self.publicar(0.0)
        self.detenido = True
        distancia = pose.x - self.x_inicial
        print(f'DETENIDO · inicial={self.x_inicial:.6f} medida={pose.x:.6f} '
              f'distancia={distancia:.6f} error={error:.6f}')


def main():
    rclpy.init()
    nodo = ControlDistancia()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
