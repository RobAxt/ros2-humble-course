"""Pruebas de callbacks con dobles, sin instalar ROS ni arrancar procesos."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
from types import SimpleNamespace
import unittest
from unittest.mock import patch

REFERENCIAS = Path(__file__).resolve().parents[1] / 'curso/01_turtlesim/referencias03'


class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.ordenes = []

    def create_subscription(self, tipo, tema, callback, profundidad):
        self.callback = callback

    def create_publisher(self, tipo, tema, profundidad):
        return SimpleNamespace(publish=lambda msg: self.ordenes.append(msg.linear.x))


def cargar(archivo, clase):
    dobles = {
        'rclpy': SimpleNamespace(),
        'rclpy.executors': SimpleNamespace(ExternalShutdownException=Exception),
        'rclpy.node': SimpleNamespace(Node=Nodo),
        'turtlesim.msg': SimpleNamespace(Pose=object, Color=object),
        'geometry_msgs.msg': SimpleNamespace(
            Twist=lambda: SimpleNamespace(linear=SimpleNamespace(x=0.0))),
    }
    with patch.dict('sys.modules', dobles):
        return runpy.run_path(str(REFERENCIAS / archivo))[clase]


def observar(nodo, muestra):
    texto = StringIO()
    with redirect_stdout(texto):
        nodo.callback(muestra)
    return texto.getvalue().splitlines()


class Pruebas(unittest.TestCase):
    def test_quinta_pose_constante(self):
        lector = cargar('03_pose_OOP.py', 'LectorPose')()
        pose = SimpleNamespace(x=2., y=3., theta=0.)
        for i in range(1, 11):
            self.assertEqual(bool(observar(lector, pose)), i in (5, 10))

    def test_color_constante_y_cambio_en_decima(self):
        lector = cargar('04_color.py', 'LectorColor')
        for rojo in (False, True):
            nodo = lector()
            color = SimpleNamespace(r=0, g=0, b=0)
            self.assertEqual(len(observar(nodo, color)), 1)
            for _ in range(8):
                self.assertFalse(observar(nodo, color))
            if rojo:
                color.r = 255
            self.assertEqual(len(observar(nodo, color)), 2 if rojo else 1)
            self.assertFalse(observar(nodo, color))

    def test_llegada_y_nuevo_origen(self):
        control = cargar('08_control_distancia.py', 'ControlDistancia')
        for origen, exceso in [(0., 0.), (1., 0.008), (5.5, 0.)]:
            nodo = control()
            for x in (origen, origen + .8):
                self.assertFalse(observar(nodo, SimpleNamespace(x=x)))
            self.assertEqual(nodo.x_objetivo, origen + 1.)
            llegada = SimpleNamespace(x=origen + 1. + exceso)
            self.assertEqual(len(observar(nodo, llegada)), 1)
            self.assertTrue(nodo.detenido)
            for muestra in (llegada, SimpleNamespace(x=origen)):
                self.assertFalse(observar(nodo, muestra))
            self.assertEqual(nodo.ordenes, [.5, .5, 0.])


if __name__ == '__main__':
    unittest.main()
