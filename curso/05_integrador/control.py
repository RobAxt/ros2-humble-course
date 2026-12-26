"""Seguimiento de puntos para TurtleSim. Ejecutar con make integrador."""
import csv
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import monotonic

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import Float32
from turtlesim.msg import Pose

from ley import PUNTOS, TOLERANCIA, calcular, vencimiento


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
        ahora = monotonic()
        if vencimiento(ahora, inicio, ultima):
            return
        objetivo = PUNTOS[punto]
        distancia, v, w = calcular(pose, objetivo)
        orden = Twist()
        orden.linear.x, orden.angular.z = v, w
        motor.publish(orden)
        if distancia is None:
            return
        ultima = ahora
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
            motivo = vencimiento(monotonic(), inicio, ultima)
            if motivo:
                raise SystemExit(motivo)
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
