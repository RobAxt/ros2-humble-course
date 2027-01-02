"""Comparar tres nodos descubiertos con uno que atiende callbacks."""
import argparse
import os

import rclpy
from rclpy.executors import ExternalShutdownException


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--spin', action='store_true', help='Atender solo a sensor')
    args = parser.parse_args()
    rclpy.init(args=[])
    sensor = rclpy.create_node('sensor')
    controlador = rclpy.create_node('controlador')
    supervisor = rclpy.create_node('supervisor')
    print(f'PID: {os.getpid()}')
    try:
        if args.spin:
            rclpy.spin(sensor)
        else:
            input('Enter para terminar… ')
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        sensor.destroy_node()
        controlador.destroy_node()
        supervisor.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
