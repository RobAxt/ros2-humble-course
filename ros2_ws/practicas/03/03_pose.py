"""Cada mensaje de pose dispara una llamada a mostrar."""
import rclpy
import time
from rclpy.executors import ExternalShutdownException
from turtlesim.msg import Pose


def mostrar(pose):
    print(f't={time.monotonic():.3f} '
          f'x={pose.x:.3f} '
          f'y={pose.y:.3f} '
          f'rumbo={pose.theta:.3f} rad')

    time.sleep(0.1)

rclpy.init()
nodo = rclpy.create_node('lector_pose')
nodo.create_subscription(Pose, '/turtle1/pose', mostrar, 1000)
try:
    print('Mové la tortuga con make mando. Terminá con Ctrl+C.')
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
