"""Adaptador ROS del integrador. Usar únicamente con TurtleSim."""
import csv
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import monotonic
import sys

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import Float32
from turtlesim.msg import Pose

if not Path(__file__).with_name('ley.py').is_file():
    sys.exit('Falta ley.py junto a control.py')
import ley

CAMPOS = ('s punto x y objetivo_x objetivo_y error v w utc edad_pose_s '
          'error_angular_rad estado evento motivo publicacion').split()


def ejecutar(nodo, registro):
    motor = nodo.create_publisher(Twist, '/turtle1/cmd_vel', 1)
    grafico = nodo.create_publisher(Float32, '/curso/error', 10)
    tabla = csv.DictWriter(registro, fieldnames=CAMPOS)
    tabla.writeheader()
    inicio = monotonic()
    ultima = None
    punto = 0
    estado = 'esperando'
    motivo = ''

    def anotar(evento, ahora=None, **campos):
        t = monotonic() if ahora is None else ahora
        x, y = ley.PUNTOS[punto]
        tabla.writerow(dict(s=t-inicio, punto=punto+1, objetivo_x=x, objetivo_y=y,
                            utc=datetime.now(timezone.utc).isoformat(),
                            edad_pose_s=None if ultima is None else t-ultima,
                            estado=estado, evento=evento, motivo=motivo, **campos))

    def publicar(v, w):
        orden = Twist()
        orden.linear.x, orden.angular.z = float(v), float(w)
        if not v and not w:
            anotar('intento_cero', v=v, w=w, publicacion='intento')
        motor.publish(orden)
        anotar('envio', v=v, w=w, publicacion='solicitada')

    def recibir(pose):
        nonlocal ultima, punto, estado, motivo
        t = monotonic()
        if ley.vencimiento(t, inicio, ultima):
            return
        d, v, w, angulo = ley.calcular(pose, ley.PUNTOS[punto])
        if d is None:
            estado = 'sin_validez'
            anotar('invalida', t)
            publicar(0., 0.)
            return
        ultima, estado = t, 'siguiendo'
        anotar('muestra', t, x=pose.x, y=pose.y, error=d, error_angular_rad=angulo,
               v=v, w=w, publicacion='calculada')
        publicar(v, w)
        grafico.publish(Float32(data=float(d)))
        if d <= ley.TOLERANCIA:
            print('Punto alcanzado:', punto+1, flush=True)
            if punto+1 == len(ley.PUNTOS):
                estado, motivo = 'completo', 'metas alcanzadas'
                anotar('llegada')
            else:
                anotar('cambio_meta')
                punto += 1
            registro.flush()

    anotar('inicio')
    nodo.create_subscription(Pose, '/turtle1/pose', recibir, 1)
    try:
        while not motivo:
            rclpy.spin_once(nodo, timeout_sec=.05)
            if not motivo:
                motivo = ley.vencimiento(monotonic(), inicio, ultima) or ''
                if motivo:
                    estado = 'abortado'
                    anotar('vencimiento')
    except (KeyboardInterrupt, ExternalShutdownException):
        estado, motivo = 'interrumpido', 'interrupción externa'
        anotar('interrupcion')
    except Exception as exc:
        estado, motivo = 'error', f'{type(exc).__name__}: {exc}'
        raise
    finally:
        propagando = sys.exc_info()[0] is not None
        try:
            if rclpy.ok():
                publicar(0., 0.)
        except Exception as exc:
            if not motivo:
                motivo = str(exc)
            anotar('fallo_envio', publicacion='fallida')
            if not propagando:
                raise
        finally:
            anotar('salida')
    if estado != 'completo':
        raise SystemExit(motivo)


def main():
    print('Ley:', Path(ley.__file__).resolve(), flush=True)
    rclpy.init()
    nodo = rclpy.create_node('control_posicion')
    try:
        with NamedTemporaryFile(mode='w', newline='', encoding='utf-8',
                                dir=Path.home() / 'ros2_ws', prefix='trayectoria_',
                                suffix='.csv', delete=False) as registro:
            print('Registro:', registro.name, flush=True)
            ejecutar(nodo, registro)
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
