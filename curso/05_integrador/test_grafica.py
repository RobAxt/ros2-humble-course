"""Datos sintéticos, sin ROS. Ejecutar con Matplotlib en la consola del curso."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from graficar import graficar


class Grafica(unittest.TestCase):
    def test_formatos(self):
        encabezado = 's,punto,x,y,objetivo_x,objetivo_y,error,v,w'
        muestra = '0,1,0,0,1,0,1,1,0'
        with TemporaryDirectory() as tmp:
            ruta = Path(tmp) / 'sintetico.csv'
            for texto in [encabezado, encabezado+'\n'+muestra,
                          encabezado+',evento,estado,error_angular_rad\n'
                          '0,1,,,1,0,,,,inicio,esperando,\n'
                          '5,1,,,1,0,,,,vencimiento,abortado,']:
                ruta.write_text(texto)
                self.assertTrue(graficar(ruta).read_bytes().startswith(b'\x89PNG'))


if __name__ == '__main__':
    unittest.main()
