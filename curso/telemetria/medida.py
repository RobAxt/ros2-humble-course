"""Sensor sintético para probar la interfaz y los nombres relativos."""
import rclpy
from curso_interfaces.msg import Medida
from rclpy.executors import ExternalShutdownException

rclpy.init()
nodo = rclpy.create_node('sensor')
nodo.declare_parameter('valor', 1.0)
salida = nodo.create_publisher(Medida, 'lectura', 10)


def emitir():
    salida.publish(Medida(distancia=nodo.get_parameter('valor').value))


nodo.create_timer(0.5, emitir)
try:
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
