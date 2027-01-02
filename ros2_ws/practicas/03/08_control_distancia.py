import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class ControlDistancia(Node):
    def __init__(self):
        super().__init__('control_distancia')
        self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 1)
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 1)
        self.distancia_objetivo = None
        self.x_inicial = None
        self.detenido = False

    def pose_callback(self, pose_msg):
        if self.detenido:
            return
        if self.distancia_objetivo is None:
            self.x_inicial = pose_msg.x
            self.distancia_objetivo = pose_msg.x + 1.0  # Establecemos un objetivo a 1 unidades adelante
            self.comando(1.0)  # Comenzamos moviéndonos hacia adelante
            print(f'Posición inicial: x={pose_msg.x:.6f}')
            print(f'Objetivo: x={self.distancia_objetivo:.6f}')
            print(f'Estado: AVANZANDO')
        else:
            if pose_msg.x < self.distancia_objetivo:
                self.comando(1.0)  # Continuamos moviéndonos hacia adelante
                print(f'Posición actual: x={pose_msg.x:.6f}')
            else:
                self.comando(0.0)
                self.detenido = True

                distancia = pose_msg.x - self.x_inicial
                error = self.distancia_objetivo - pose_msg.x

                print(f'Posición inicial: x={self.x_inicial:.6f}')
                print(f'Posición actual: x={pose_msg.x:.6f}')
                print(f'Posición objetivo: x={self.distancia_objetivo:.6f}')
                print(f'Distancia recorrida: {distancia:.6f}')
                print(f'Error de posición: {error:.6f}')
                print('Estado: DETENIDO')          

    def comando(self, velocidad):
        mensaje = Twist()
        mensaje.linear.x = velocidad
        self.publisher.publish(mensaje)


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