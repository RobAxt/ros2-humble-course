"""Mostrar una de cada cinco llamadas, incluso en reposo."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Pose


class LectorPose(Node):
    def __init__(self):
        super().__init__('lector_pose')
        self.contador = 0
        self.create_subscription(Pose, '/turtle1/pose', self.mostrar, 1)

    def mostrar(self, pose):
        self.contador += 1
        if self.contador % 5 == 0:
            print(f'Muestra {self.contador}: x={pose.x:.3f} y={pose.y:.3f} '
                  f'rumbo={pose.theta:.3f} rad')


if __name__ == '__main__':
    rclpy.init()
    nodo = LectorPose()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()
