"""Escritor persistente para distinguir historia y tráfico en vivo."""
import rclpy
from rclpy.qos import QoSProfile, DurabilityPolicy, ReliabilityPolicy
from std_msgs.msg import String


def main():
    rclpy.init()
    nodo = rclpy.create_node('historia')
    perfil = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL,
                        reliability=ReliabilityPolicy.RELIABLE)
    salida = nodo.create_publisher(String, '/q', perfil)
    try:
        numero = 1
        while True:
            salida.publish(String(data=f'muestra {numero}'))
            input(f'Enviada {numero}. Enter para emitir la siguiente… ')
            numero += 1
    except (EOFError, KeyboardInterrupt):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
