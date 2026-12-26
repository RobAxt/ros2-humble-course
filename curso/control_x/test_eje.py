import unittest
from eje import velocidad, revisar


class Eje(unittest.TestCase):
    def test_mando(self):
        for signo in (1, -1):
            for kp in (1., 2.):
                self.assertEqual(velocidad(signo*.5, kp), signo*.5*kp)
                self.assertEqual(velocidad(signo*4, kp), signo*2)
                for e in (0, .08):
                    self.assertEqual(velocidad(signo*e, kp), 0)

    def test_datos(self):
        for valor in (float('nan'), float('inf'), -float('inf')):
            for args in ((valor, 1.), (1., valor)):
                with self.assertRaises(ValueError):
                    velocidad(*args)

    def test_silencio(self):
        revisar(2.499, 2, 0)
        for t in (2.5, 2.501):
            with self.assertRaises(TimeoutError):
                revisar(t, 2, 0)


if __name__ == '__main__':
    unittest.main()
