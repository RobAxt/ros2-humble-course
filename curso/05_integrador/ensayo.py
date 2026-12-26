"""Prueba en consola aislada con Qt offscreen. Ejecutar sin otros nodos."""
import csv
import os
from pathlib import Path
import subprocess
import sys
from time import monotonic

import rclpy
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

if (os.getenv('ROS_LOCALHOST_ONLY') != '1' or
        os.getenv('QT_QPA_PLATFORM') != 'offscreen' or
        os.getenv('ROS_DOMAIN_ID') != '68'):
    sys.exit('Usá el dominio 68 de la consola aislada.')

rclpy.init()
nodo = rclpy.create_node('banco')
estados = []
nodo.create_subscription(String, '/curso/estado', lambda m: estados.append(m.data), 10)
ordenes = []
nodo.create_subscription(Twist, '/turtle1/cmd_vel',
                         lambda m: ordenes.append((m.linear.x, m.angular.z)), 100)


def esperar(segundos, accion=None):
    fin = monotonic() + segundos
    while monotonic() < fin:
        if accion:
            accion()
        rclpy.spin_once(nodo, timeout_sec=.02)


def comprobar(condicion, caso):
    if not condicion:
        raise RuntimeError(caso)


def prueba(caso):
    ordenes.clear()
    with subprocess.Popen([sys.executable, str(Path(__file__).with_name('control.py'))],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as proceso:
        try:
            if caso in ('corte', 'invalida'):
                def emitir(x):
                    fuente.publish(Pose(x=x, y=5.5))
                esperar(1.5, lambda: emitir(5.5))
                comprobar(any(v > 0 for v, w in ordenes), 'sin avance')
                if caso == 'invalida':
                    esperar(.15, lambda: emitir(float('nan')))
                    comprobar(ordenes[-1] == (0., 0.), 'no frenó ante NaN')
                    esperar(.15, lambda: emitir(5.5))
                    comprobar(ordenes[-1][0] > 0, 'no recuperó')
            limite = monotonic() + 65
            while proceso.poll() is None and monotonic() < limite:
                esperar(.05)
            salida = proceso.communicate(timeout=2)[0]
            esperar(.2)
            print(caso, salida, ordenes[-1:], flush=True)
            comprobar(ordenes and ordenes[-1] == (0., 0.), 'falta cero final')
            ruta = salida.split('Registro: ')[1].splitlines()[0]
            with open(ruta) as archivo:
                filas = list(csv.DictReader(archivo))
            eventos = [f['evento'] for f in filas]
            comprobar(eventos[0] == 'inicio' and eventos[-1] == 'salida' and
                      eventos.count('salida') == 1 and filas[-1]['motivo'], 'cierre CSV')
            comprobar(eventos[-3:-1] == ['intento_cero', 'envio'], 'cero CSV')
            if caso != 'nominal':
                edad = filas[-1]['s' if caso == 'inicio' else 'edad_pose_s']
                comprobar(float(edad) >= (5 if caso == 'inicio' else .5), 'salida prematura')
            if caso == 'inicio':
                comprobar(all(not f['edad_pose_s'] and not f['x'] for f in filas), caso)
            if caso == 'invalida':
                comprobar('muestra' in eventos[eventos.index('invalida')+1:], caso)
            if caso == 'nominal':
                comprobar(proceso.returncode == 0, caso)
                finales = {int(f['punto']): f for f in filas if f['evento'] == 'muestra'}
                comprobar(eventos.count('cambio_meta') == 3 and eventos.count('llegada') == 1, caso)
                comprobar(set(finales) == {1, 2, 3, 4} and
                          all(float(f['error']) <= .08 for f in finales.values()), caso)
            else:
                comprobar(eventos.count('vencimiento') == 1 and not filas[-1]['x'], caso)
                motivo = 'Sin posición' if caso == 'inicio' else 'interrumpió'
                comprobar(proceso.returncode != 0 and motivo in salida, caso)
        finally:
            if proceso.poll() is None:
                proceso.terminate()


esperar(1)
comprobar(set(nodo.get_node_names()) == {'banco'}, 'Hay otros nodos')
prueba('inicio')
fuente = nodo.create_publisher(Pose, '/turtle1/pose', 1)
with subprocess.Popen([sys.executable, '/curso/04_supervision/monitor.py']) as monitor:
    try:
        prueba('corte')
        esperar(2.4)
        comprobar(estados and estados[-1] == 'SIN_ACTUALIZACION', 'sin alarma')
        estados.clear()
        prueba('invalida')
        comprobar('NORMAL' in estados, 'el supervisor no se recuperó')
    finally:
        monitor.terminate()
nodo.destroy_publisher(fuente)
with subprocess.Popen(['ros2', 'run', 'turtlesim', 'turtlesim_node'],
                      start_new_session=True) as sim:
    try:
        prueba('nominal')
    finally:
        if sim.poll() is None:
            import signal
            os.killpg(sim.pid, signal.SIGINT)
nodo.destroy_node()
rclpy.shutdown()
