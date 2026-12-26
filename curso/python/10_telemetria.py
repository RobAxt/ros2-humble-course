"""Primer nodo. En otra aula ejecutá ros2 topic echo /curso/rpm."""
import rclpy
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import Float32


def main():
    rclpy.init()
    nodo = rclpy.create_node("encoder_simulado")
    salida = nodo.create_publisher(Float32, "/curso/rpm", 10)

    def medir():
        salida.publish(Float32(data=1500.0))

    # ROS llama a medir cada 0,1 s. Probá 0,2 s y medí la frecuencia.
    nodo.create_timer(0.1, medir)
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
