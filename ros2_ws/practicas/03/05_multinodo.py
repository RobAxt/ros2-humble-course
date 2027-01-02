import os
import rclpy

rclpy.init()

sensor = rclpy.create_node('sensor')
controlador = rclpy.create_node('controlador')
supervisor = rclpy.create_node('supervisor')

print(f'PID: {os.getpid()}')

try:
    rclpy.spin(sensor)
except KeyboardInterrupt:
    pass

input('Presioná Enter para finalizar...')

sensor.destroy_node()
controlador.destroy_node()
supervisor.destroy_node()

rclpy.try_shutdown()
