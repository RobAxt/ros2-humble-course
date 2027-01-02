"""Ejemplo para copiar al paquete pulso_aula."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import UInt32


def main(args=None):
    rclpy.init(args=args)
    nodo = Node('pulso')
    salida = nodo.create_publisher(UInt32, '/curso/pulso', 10)
    secuencia = 0

    def emitir():
        nonlocal secuencia
        secuencia = (secuencia + 1) % (2 ** 32)
        salida.publish(UInt32(data=secuencia))

    nodo.create_timer(0.5, emitir)
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
