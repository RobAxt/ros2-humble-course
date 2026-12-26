"""Generá un PNG nuevo para cada ensayo, incluso si repetís el análisis."""
import csv
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ruta = Path(sys.argv[1])
with ruta.open() as archivo:
    filas = list(csv.DictReader(archivo))
if not filas:
    raise SystemExit('Sin muestras válidas')


def columna(nombre):
    return [float(f[nombre]) for f in filas]


fig, (plano, curva) = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
plano.plot(columna('x'), columna('y'), label='Pose')
plano.scatter(columna('objetivo_x'), columna('objetivo_y'), marker='x', label='Metas activas')
plano.set(xlabel='x [u]', ylabel='y [u]', aspect='equal')
plano.legend()
curva.plot(columna('s'), columna('error'))
curva.set(xlabel='Tiempo [s]', ylabel='Distancia [u]')
with NamedTemporaryFile(dir=ruta.parent, suffix='.png', delete=False) as imagen:
    fig.savefig(imagen, format='png')
    print(imagen.name)
