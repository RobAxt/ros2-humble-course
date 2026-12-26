"""Primer ejercicio de ROS 2. Usar solo con TurtleSim."""

import time

import rclpy
from geometry_msgs.msg import Twist


def avanzar(publicador, velocidad, segundos):
    orden = Twist()  # Todos los campos empiezan en cero.
    orden.linear.x = velocidad
    print(f'Avanzando a {velocidad} unidades/s durante {segundos} s')

    # Repetimos la orden cada 50 ms para mantener el movimiento.
    fin = time.monotonic() + segundos
    while time.monotonic() < fin:
        publicador.publish(orden)
        time.sleep(0.05)

    publicador.publish(Twist())  # Velocidad cero para frenar.


def main():
    rclpy.init()
    nodo = rclpy.create_node('primeros_avances')
    publicador = nodo.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    try:
        # Esperamos a que TurtleSim se conecte antes de empezar.
        limite = time.monotonic() + 5
        while publicador.get_subscription_count() == 0:
            if time.monotonic() >= limite:
                print('Sin suscriptores. Abrí make sim y ejecutá de nuevo.')
                return
            time.sleep(0.1)

        # Editá estas líneas para cambiar la secuencia.
        avanzar(publicador, velocidad=1.0, segundos=1.0)
        time.sleep(1.0)
        avanzar(publicador, velocidad=2.0, segundos=1.0)
        print('Secuencia terminada.')
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
