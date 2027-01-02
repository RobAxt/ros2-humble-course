"""Análisis posterior. Acepta el CSV de eventos y el formato original."""
import argparse
import csv
from pathlib import Path
from tempfile import NamedTemporaryFile

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def graficar(ruta, svg=False):
    with ruta.open(encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        columnas = lector.fieldnames or []
        filas = list(lector)
    fig, paneles = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    plano, distancia, angular, velocidades = paneles.flat
    plano.set(xlabel='x [u]', ylabel='y [u]', aspect='equal', title='Trayectoria y metas (×)')
    distancia.set(ylabel='Distancia [u]')
    angular.set(ylabel='Error de rumbo [rad]')
    velocidades.set(ylabel='Velocidades calculadas por el control')
    tiempo = (distancia, angular, velocidades)
    for ax in tiempo:
        ax.set_xlabel('Tiempo desde el inicio [s]')
    for ax in paneles.flat:
        ax.grid(alpha=.2)
    datos, metas, marcas = [], {}, []
    anterior = None
    for f in filas:
        evento = f.get('evento', 'muestra')
        t = float(f['s'])
        if evento == 'muestra':
            if 'evento' not in columnas and anterior and anterior['punto'] != f['punto']:
                marcas.append((t, 'cambio_meta'))
            if anterior and (anterior['punto'] != f['punto'] or t-float(anterior['s']) >= .5):
                datos.append(None)
            metas[f['punto']] = float(f['objetivo_x']), float(f['objetivo_y'])
            datos.append(f)
            anterior = f
        elif evento in ('cambio_meta', 'invalida', 'vencimiento', 'interrupcion', 'fallo_envio'):
            if not marcas or evento != 'invalida' or anterior:
                marcas.append((t, evento))
            anterior = None
            datos.append(None)
        elif evento == 'salida' and f['estado'] == 'error':
            marcas.append((t, 'error'))

    def serie(campo):
        return [float(f[campo]) if f and f.get(campo) else float('nan') for f in datos]

    if metas:
        plano.plot(serie('x'), serie('y'), '.-', markersize=2)
        for punto, (x, y) in metas.items():
            plano.scatter(x, y, c='darkred', marker='x', s=75)
            plano.annotate(punto, (x, y), xytext=(5, 5), textcoords='offset points')
        distancia.plot(serie('s'), serie('error'), '.-', markersize=2)
        angular.plot(serie('s'), serie('error_angular_rad'), '.-', markersize=2)
        for campo, etiqueta in [('v', 'v [u/s]'), ('w', 'ω [rad/s]')]:
            velocidades.plot(serie('s'), serie(campo), '.-', markersize=2, label=etiqueta)
        velocidades.legend()
    else:
        plano.text(.5, .5, 'Sin muestras válidas', ha='center', transform=plano.transAxes)
    if 'error_angular_rad' not in columnas:
        angular.set_title('CSV anterior sin error angular')
    for t, evento in marcas:
        for ax in tiempo:
            ax.axvline(t, linestyle='--', alpha=.7,
                       color='teal' if evento == 'cambio_meta' else 'crimson')
    fig.suptitle('Líneas verticales · verde = cambio de meta · rojo = fallo o interrupción')
    with NamedTemporaryFile(dir=ruta.parent, suffix='.svg' if svg else '.png',
                           delete=False) as imagen:
        fig.savefig(imagen, format='svg' if svg else 'png', metadata={'Date': None} if svg else None)
    plt.close(fig)
    return Path(imagen.name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('archivo', type=Path)
    parser.add_argument('--svg', action='store_true')
    args = parser.parse_args()
    print(graficar(args.archivo, args.svg))
