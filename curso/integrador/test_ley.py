import math
import unittest
from types import SimpleNamespace
from ley import calcular, vencimiento, PUNTOS, TOLERANCIA


def pose(theta=0.0):
    return SimpleNamespace(x=0., y=0., theta=theta)


class Control(unittest.TestCase):
    def test_cuadrantes(self):
        for x in (-1., 1.):
            for y in (-1., 1.):
                d, v, w, a = calcular(pose(), (x, y))
                self.assertAlmostEqual(a, math.atan2(y, x))
                self.assertAlmostEqual(d, math.sqrt(2))
                self.assertEqual((v, w), (0., 3*y))
        self.assertEqual(calcular(pose(2.), (0., 0.)), (0., 0., 0., None))

    def test_fronteras(self):
        for t, ultima in [(5, None), (6, 5.5), (60, 59.9)]:
            self.assertIsNone(vencimiento(t-.001, 0, ultima))
            for delta in (0., .001):
                self.assertTrue(vencimiento(t+delta, 0, ultima))
        for t in range(1, 10):
            self.assertIsNone(vencimiento(t, 0, t-.01))
        self.assertGreater(calcular(pose(), (.081, 0))[1], 0)
        for a in (.199, .201):
            self.assertEqual(calcular(pose(a), (1, 0))[1] > 0, a < .2)

    def test_cruce(self):
        for signo in (-1, 1):
            _, _, w, _ = calcular(pose(signo*(math.pi-.01)), (-1., -signo*.01))
            self.assertAlmostEqual(w, signo*.08, places=5)

    def test_limites(self):
        self.assertEqual(calcular(pose(), (TOLERANCIA, 0))[1:3], (0., 0.))
        self.assertEqual(calcular(pose(), (10., 0))[1:3], (2., 0.))
        for y in (-1, 1):
            self.assertEqual(calcular(pose(), (0, y))[1:3], (0., 3.*y))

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
                self.assertEqual(calcular(p, PUNTOS[0]), (None, 0., 0., None))

    def test_meta_invalida(self):
        for valor in (math.inf, -math.inf, math.nan):
            for meta in ((valor, 1.), (1., valor)):
                self.assertEqual(calcular(pose(), meta), (None, 0., 0., None))

    def test_recepcion_repetida(self):
        ultima = None
        for t in (1., 1.49, 1.98):
            self.assertIsNone(vencimiento(t, 0, ultima))
            self.assertGreater(calcular(pose(), (1., 0.))[1], 0)
            ultima = t
        self.assertTrue(vencimiento(2.49, 0, ultima))

    def test_recorrido(self):
        p = pose()
        p.x = p.y = 5.54
        pasos = 0
        for meta in [*PUNTOS, (6., 8.)]:
            while pasos < 3000:
                d, v, w, _ = calcular(p, meta)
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
