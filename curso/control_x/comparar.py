"""Ensayos sobre X con una sola TurtleSim. Graficar al terminar."""
import csv
import math
from pathlib import Path
from tempfile import mkdtemp
from time import monotonic

import rclpy
from geometry_msgs.msg import Twist
from std_srvs.srv import Empty
from turtlesim.msg import Pose
from eje import velocidad, revisar


def graficar(datos, destino):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
    for nombre, filas in datos.items():
        ax.plot([f[0] for f in filas], [f[1] for f in filas], label=nombre)
    ax.axhline(filas[0][2], color='black', linestyle='--', label='Referencia')
    ax.set(xlabel='Tiempo desde el inicio del ensayo [s]', ylabel='x [u]')
    ax.grid(alpha=.3)
    ax.legend()
    fig.savefig(destino)
    plt.close(fig)


def ejecutar(nodo, carpeta):
    muestra = None

    def recibir(pose):
        nonlocal muestra
        muestra = monotonic(), pose

    nodo.create_subscription(Pose, '/turtle1/pose', recibir, 1)
    reset = nodo.create_client(Empty, '/reset')
    canal = '/turtle1/cmd_vel'
    if not reset.wait_for_service(timeout_sec=5) or nodo.count_publishers(canal):
        raise RuntimeError('Abrí solo TurtleSim y cerrá los mandos')
    motor = nodo.create_publisher(Twist, canal, 1)
    datos = {}
    origen = None
    for nombre, kp, duracion in [('Tiempo', None, 3.), ('Tiempo +10 %', None, 3.3),
                                 ('P 1/s', 1., None), ('P 2/s', 2., None)]:
        futuro = reset.call_async(Empty.Request())
        rclpy.spin_until_future_complete(nodo, futuro, timeout_sec=5)
        if not futuro.done() or futuro.result() is None:
            raise RuntimeError('Falló reset')
        limite = monotonic() + 5
        muestra = None
        while True:
            rclpy.spin_once(nodo, timeout_sec=.05)
            if monotonic() >= limite:
                raise TimeoutError('Sin pose inicial centrada o sin receptor de Twist')
            if muestra and motor.get_subscription_count():
                p = muestra[1]
                if (abs(p.theta) < .001 and abs(p.linear_velocity) < .001 and
                        math.hypot(p.x-5.544445, p.y-5.544445) < .01):
                    break
        if origen is None:
            origen = p.x
        if abs(p.x-origen) > .001 or nodo.count_publishers(canal) != 1:
            raise RuntimeError('Inicio desigual o mando concurrente')
        referencia = origen + 3.
        datos[nombre] = filas = []
        inicio = ultima = monotonic()
        detenido = None
        try:
            while True:
                rclpy.spin_once(nodo, timeout_sec=.05)
                revisar(monotonic(), ultima, inicio)
                if muestra[0] <= ultima:
                    continue
                ultima, p = muestra
                if (not all(map(math.isfinite, (p.x, p.y, p.theta))) or
                        abs(p.theta) > .001 or abs(p.y-5.544445) > .01):
                    raise ValueError('Se perdió el movimiento sobre X')
                t = ultima - inicio
                error = referencia - p.x
                v = velocidad(error, kp) if kp else float(t < duracion)
                if v == 0 and detenido is None:
                    detenido = t
                orden = Twist()
                orden.linear.x = v if detenido is None else 0.
                motor.publish(orden)
                filas.append((t, p.x, referencia, error, orden.linear.x))
                if detenido is not None and t - detenido >= .25:
                    break
        finally:
            if rclpy.ok():
                motor.publish(Twist())
        pico = max(0., -min(f[3] for f in filas))
        print(f'{nombre}: error={error:.4f} u, duración={detenido:.3f} s, '
              f'sobrepaso={pico:.4f} u, muestras={len(filas)}', flush=True)
        with (carpeta / f'prueba_{len(datos)}.csv').open('x') as archivo:
            tabla = csv.writer(archivo)
            tabla.writerow(['s', 'x', 'x_ref', 'error', 'v'])
            tabla.writerows(filas)
    graficar(datos, carpeta / 'comparacion.png')


if __name__ == '__main__':
    carpeta = Path(mkdtemp(prefix='eje_', dir=Path.home() / 'ros2_ws'))
    print(carpeta, flush=True)
    rclpy.init()
    nodo = rclpy.create_node('comparador_x')
    try:
        ejecutar(nodo, carpeta)
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()
