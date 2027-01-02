import unittest
from estado import evaluar


class Pruebas(unittest.TestCase):
    def test_plazo(self):
        self.assertEqual(evaluar(2.999, 1, 5, 5), 'NORMAL')
        for t in (3, 3.001):
            self.assertEqual(evaluar(t, 1, 5, 5), 'SIN_ACTUALIZACION')
            self.assertEqual(evaluar(t, t, 5, 5), 'NORMAL')

    def test_inicio(self):
        self.assertEqual(evaluar(3, None, 0, 0), 'SIN_DATOS')

    def test_centro_quieto(self):
        self.assertEqual(evaluar(3, 2, 5.5, 5.5), 'NORMAL')

    def test_cuatro_bordes(self):
        for x, y in [(1, 5), (10, 5), (5, 1), (5, 10)]:
            self.assertEqual(evaluar(3, 3, x, y), 'BORDE')

    def test_perdida_tiene_prioridad(self):
        self.assertEqual(evaluar(5, 3, 1, 5), 'SIN_ACTUALIZACION')

    def test_recuperacion(self):
        self.assertEqual(evaluar(5, 4.9, 5, 5), 'NORMAL')

    def test_margen(self):
        self.assertEqual(evaluar(3, 3, 2, 5, margen=2), 'BORDE')

    def test_invalida(self):
        self.assertEqual(evaluar(3, 3, float('nan'), 5), 'INVALIDA')


if __name__ == '__main__':
    unittest.main(verbosity=2)
