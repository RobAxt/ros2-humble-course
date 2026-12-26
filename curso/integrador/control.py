"""Seguimiento de puntos para TurtleSim. Ejecutar con make integrador."""
import csv
from math import atan2, sin, cos, hypot, isfinite
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import monotonic

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import Float32
from turtlesim.msg import Pose

PUNTOS = [(7.5, 5.5), (7.5, 7.5), (5.5, 7.5), (5.5, 5.5)]
TOLERANCIA = 0.08


def calcular(pose, objetivo):
    dx = objetivo[0] - pose.x
    dy = objetivo[1] - pose.y
    distancia = hypot(dx, dy)
    angulo = atan2(dy, dx) - pose.theta
    error = atan2(sin(angulo), cos(angulo))  # Giro más corto.
    orden = Twist()
    if distancia > TOLERANCIA:
        orden.angular.z = max(-3.0, min(3.0, 4 * error))
        if abs(error) < 0.2:
            orden.linear.x = min(2.0, 2 * distancia)
    return distancia, orden


def main():
    rclpy.init()
    nodo = rclpy.create_node("control_posicion")
    motor = nodo.create_publisher(Twist, "/turtle1/cmd_vel", 1)
    grafico = nodo.create_publisher(Float32, "/curso/error", 10)
    registro = NamedTemporaryFile(mode="w", dir=Path.home() / "ros2_ws",
                                  prefix="trayectoria_", suffix=".csv", delete=False)
    tabla = csv.writer(registro)
    tabla.writerow(["s", "punto", "x", "y", "objetivo_x", "objetivo_y", "error", "v", "w"])
    print("Registro:", registro.name, flush=True)
    inicio = monotonic()
    ultima = None
    punto = 0

    def recibir(pose):
        nonlocal ultima, punto
        if not all(map(isfinite, (pose.x, pose.y, pose.theta))):
            motor.publish(Twist())
            return
        ultima = monotonic()
        objetivo = PUNTOS[punto]
        distancia, orden = calcular(pose, objetivo)
        motor.publish(orden)
        grafico.publish(Float32(data=distancia))
        tabla.writerow([ultima - inicio, punto + 1, pose.x, pose.y, *objetivo,
                        distancia, orden.linear.x, orden.angular.z])
        if distancia <= TOLERANCIA:
            punto += 1
            registro.flush()
            print("Punto alcanzado:", punto, flush=True)

    nodo.create_subscription(Pose, "/turtle1/pose", recibir, 1)
    try:
        while punto < len(PUNTOS):
            rclpy.spin_once(nodo, timeout_sec=0.1)
            ahora = monotonic()
            if ultima is None and ahora - inicio > 5:
                raise SystemExit("Sin posición. Iniciá make sim primero.")
            if ultima is not None and ahora - ultima > 0.5:
                raise SystemExit("Se interrumpió la recepción de posiciones válidas.")
            if ahora - inicio > 60:
                raise SystemExit("Tiempo máximo de recorrido superado.")
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if rclpy.ok():
            motor.publish(Twist())
        registro.close()
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
