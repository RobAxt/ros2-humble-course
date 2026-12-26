import math
import unittest
from types import SimpleNamespace
from ley import calcular, vencimiento, PUNTOS, TOLERANCIA


def pose(theta=0.0):
    return SimpleNamespace(x=0., y=0., theta=theta)


class Control(unittest.TestCase):
    def test_cruce(self):
        for signo in (-1, 1):
            _, _, w = calcular(pose(signo*(math.pi-.01)), (-1., -signo*.01))
            self.assertAlmostEqual(w, signo*.08, places=5)

    def test_limites(self):
        self.assertEqual(calcular(pose(), (TOLERANCIA, 0))[1:], (0., 0.))
        self.assertEqual(calcular(pose(), (10., 0))[1:], (2., 0.))
        for y in (-1, 1):
            self.assertEqual(calcular(pose(), (0, y))[1:], (0., 3.*y))

    def test_reloj(self):
        self.assertIsNone(vencimiento(4.99, 0, None))
        self.assertTrue(vencimiento(5, 0, None))
        self.assertTrue(vencimiento(6, 0, 5.5))
        self.assertIsNone(vencimiento(6, 0, 5.9))
        self.assertTrue(vencimiento(60, 0, 60))

    def test_invalida(self):
        for campo in ('x', 'y', 'theta'):
            for valor in (math.nan, math.inf, -math.inf):
                p = pose()
                setattr(p, campo, valor)
                self.assertEqual(calcular(p, PUNTOS[0]), (None, 0., 0.))

    def test_recorrido(self):
        p = pose()
        p.x = p.y = 5.54
        pasos = 0
        for meta in PUNTOS:
            while pasos < 3000:
                d, v, w = calcular(p, meta)
                if d <= TOLERANCIA:
                    self.assertEqual((v, w), (0., 0.))
                    break
                p.x += .02*v*math.cos(p.theta)
                p.y += .02*v*math.sin(p.theta)
                p.theta += .02*w
                pasos += 1
            else:
                self.fail('No llegó en 60 s simulados')


if __name__ == '__main__':
    unittest.main()
