"""Figuras 13–17. Solo biblioteca estándar, sin ejecutar ROS ni leer campañas por defecto."""
import argparse
import csv
from html import escape
import json
from math import ceil
from pathlib import Path
from statistics import mean

DOCS = Path(__file__).resolve().parents[1] / 'docs'
REFERENCIA = DOCS / 'datos/demoras02.json'
AZUL, VERDE, OCRE, ROJO = '#16466b', '#006b61', '#a53e0e', '#9e2141'
GRIS = '#d1dfe6'
MS = 1_000_000  # ns


def resumir(carpeta):
    """Extrae solo agregados e intervalos relativos de la primera ronda completa."""
    resultado = {}
    for hz in (10, 100, 1000):
        archivo, = carpeta.glob(f'r1_*_{hz}Hz.csv')
        with archivo.open(newline='') as f:
            filas = list(csv.DictReader(f))
        periodo = 10**9 // hz
        origen = int(filas[0]['previsto_ns'])
        parciales, totales, callbacks, tardios = [], [], [], {}
        for i, fila in enumerate(filas):
            t, e, r = (int(fila[k + '_ns']) for k in ('previsto', 'envio', 'callback'))
            if int(fila['intervalo']) != i or t != origen + i * periodo or not t <= e <= r:
                raise ValueError(f'Intervalo inconsistente en {hz} Hz, ID {i}')
            parciales.append(r - e)
            totales.append(r - t)
            callbacks.append(r)
            if r >= t + periodo:
                tardios[str(i)] = [e - t, r - e]
        if len(filas) != hz * 10:
            raise ValueError('Se esperaba una corrida completa de diez segundos')

        def stats(serie):
            orden = sorted(serie)
            return dict(media=mean(serie), p95=orden[ceil(len(serie)*95/100)-1],
                        maximo=orden[-1])

        datos = dict(n=len(filas), recepcion=stats(parciales), total=stats(totales))
        resultado[str(hz)] = datos
        if hz == 1000:
            datos['total']['p99'] = sorted(totales)[9899]
            datos['tardios'] = tardios
            datos['intervalos'] = {str(i): callbacks[i]-callbacks[i-1] for i in range(3388, 3397)}
            ancho = 25000
            grupos = [0] * (max(totales)//ancho + 1)
            for valor in totales:
                grupos[valor//ancho] += 1
            datos.update(ancho=ancho, histograma=grupos)
    return resultado


def num(x, dec=2):
    return f'{x:.{dec}f}'.replace('.', ',')


class Grafico:
    def __init__(self, alto, titulo, nota):
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{alto}" '
                    f'viewBox="0 0 900 {alto}" role="img"><title>{escape(titulo)}</title>',
                    '<rect width="100%" height="100%" fill="white"/>']
        self.texto(36, 39, titulo, 25, ancla='start', peso=700)
        self.texto(36, 70, nota, 17, ancla='start')

    def texto(self, x, y, texto, tam=17, color=AZUL, ancla='middle', peso=400):
        self.svg.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{ancla}" '
                        f'font-family="DejaVu Sans,sans-serif" font-size="{tam}" '
                        f'font-weight="{peso}" fill="{color}">{escape(str(texto))}</text>')

    def linea(self, x, y, u, v, color=GRIS, ancho=1, guiones=False):
        trazo = ' stroke-dasharray="6 4"' if guiones else ''
        self.svg.append(f'<path d="M{x:.2f} {y:.2f}L{u:.2f} {v:.2f}" '
                        f'stroke="{color}" stroke-width="{ancho}"{trazo}/>')

    def punto(self, x, y, color):
        self.svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="{color}"/>')

    def guardar(self, nombre):
        (DOCS / 'figuras' / f'02-{nombre}.svg').write_text('\n'.join(self.svg + ['</svg>'])+'\n')


def linea_temporal(d):
    g = Grafico(326, '3392 · Dos formas de poner en marcha el cronómetro',
                'Tiempo desde el inicio previsto del ciclo, en milisegundos.')
    a, b = d['tardios']['3392']
    inicio, envio, fin = 86, 86+540*a/MS, 86+540*(a+b)/MS
    for x, nombre, t in [(inicio, 'Previsto', 0), (envio, 'Publicación', a), (fin, 'Callback', a+b)]:
        g.texto(x, 111, nombre, 18, peso=700)
        g.texto(x, 137, num(t/MS, 6))
        g.linea(x, 146, x, 184, AZUL, 2)
    for x, u, tramo, valor, color in [(inicio, envio, 'Atraso del emisor', a, OCRE),
                                     (envio, fin, 'Envío a callback', b, VERDE)]:
        g.linea(x, 169, u, 169, color, 16)
        g.texto((x+u)/2, 235, tramo+' · '+num(valor/MS, 6), 17, color)
    g.linea(626, 100, 626, 186, ROJO, 3, True)
    g.texto(626, 206, 'Vence a 1 ms', 16, ROJO)
    g.linea(inicio, 261, fin, 261, AZUL, 2)
    for x in (inicio, fin):
        g.linea(x, 253, x, 269, AZUL, 3)
    g.texto(450, 300, 'Total observado · '+num((a+b)/MS, 6)+' ms', 20, peso=700)
    g.guardar('13-linea-temporal')


def frecuencias(datos):
    g = Grafico(500, 'Tres frecuencias, dos intervalos de medición',
                'Cada punto resume una corrida de 10 s. La escala es común a los dos paneles.')
    for j, (nombre, etiqueta, color) in enumerate([
            ('recepcion', 'Envío → callback', VERDE), ('total', 'Inicio previsto → callback', OCRE)]):
        x = 170+j*365
        g.texto(x+140, 113, etiqueta, 19, color, peso=700)
        for k in range(6):
            g.linea(x+56*k, 130, x+56*k, 423)
            g.texto(x+56*k, 448, num(k/2, 1), 15)
        for f, hz in enumerate(('10', '100', '1000')):
            y = 155+103*f
            if not j:
                g.texto(46, y+24, hz+' Hz', 16)
            for k, (clave, texto) in enumerate([('media','Media'), ('p95','P95'), ('maximo','Máx.')]):
                v = datos[hz][nombre][clave]/MS
                yy = y+24*k
                g.texto(x-12, yy+5, texto, 16, AZUL, 'end')
                g.linea(x, yy, x+112*v, yy, color, 3)
                g.punto(x+112*v, yy, color)
    g.texto(450, 481, 'Demora (ms)')
    g.guardar('14-demoras-por-frecuencia')


def tardios(d):
    g = Grafico(438, 'Los tres ciclos que cruzaron el plazo',
                'El primer tramo transcurrió antes de publicar. La media incluye los 10.000 ciclos.')
    g.texto(223, 108, 'Atraso del emisor', 18, OCRE, peso=700)
    g.texto(485, 108, 'Envío a callback', 18, VERDE, peso=700)
    g.texto(808, 108, 'Total (ms)', 17)
    b = d['recepcion']['media']
    filas = {'Media': [d['total']['media']-b, b], **d['tardios']}
    for i, (nombre, (a,b)) in enumerate(filas.items()):
        y = 151+60*i
        g.texto(93, y+6, nombre, 18, ancla='end')
        x = 110+450*a/MS
        g.linea(110, y, x, y, OCRE, 30)
        g.linea(x, y, x+450*b/MS, y, VERDE, 30)
        g.texto(808, y+6, num((a+b)/MS, 6))
    for i in range(8):
        g.texto(110+90*i, 378, num(i/5, 1), 16)
    g.linea(560, 123, 560, 355, ROJO, 3, True)
    g.texto(450, 414, 'Tiempo desde el inicio previsto (ms) · Plazo de 1 ms en rojo')
    g.guardar('15-mensajes-tardios')


def jitter(d):
    g = Grafico(430, 'Los vecinos de 3392 · Intervalos entre callbacks',
                'Cada punto mide desde el callback anterior hasta el ID indicado. La línea marca 1 ms.')
    g.texto(32, 96, 'ms')
    for i in range(5):
        y = 352-60*i
        g.linea(90, y, 850, y, AZUL if i==2 else GRIS, 2 if i==2 else 1, i==2)
        g.texto(69, y+6, num(i/2, 1))
    for i, (n, delta) in enumerate(d['intervalos'].items()):
        x, y = 125+85*i, 352-120*delta/MS
        color = OCRE if n in ('3392', '3393') else VERDE
        g.linea(x, 232, x, y, color, 4)
        g.punto(x, y, color)
        g.texto(x, y+(-15 if y<=232 else 26), num(delta/MS, 3), 16, color)
        g.texto(x, 379, n)
    g.texto(450, 412, 'ID del mensaje recibido')
    g.guardar('16-jitter-recepcion')


def distribucion(d):
    g = Grafico(470, 'Demora total · 10.000 ciclos a 1.000 Hz',
                'Histograma en bandas de 0,025 ms. Los puntos del pie ubican los tres ciclos tardíos.')
    escala = 250*ceil(max(d['histograma'])/250)
    for i in range(5):
        y = 350-60*i
        g.linea(94, y, 858, y)
        g.texto(80, y+5, num(i*escala/4, 1).removesuffix(',0'), 15, ancla='end')
    g.texto(45, 95, 'Ciclos', 15)
    paso = 540*d['ancho']/MS
    for i, n in enumerate(d['histograma']):
        if n:
            x = 94+(i+.5)*paso
            g.linea(x, 350, x, 350-240*n/escala, VERDE, paso-1)
    for i, (k, nombre) in enumerate([('p95','P95'), ('p99','P99'), ('maximo','Máximo')]):
        v = d['total'][k]/MS
        x, y = 94+540*v, 139+45*i
        g.linea(x, y, x, 354, OCRE, 2, True)
        pos = x+10 if i<2 else x-10
        g.texto(pos, y-6, nombre+' · '+num(v, 6), 17, OCRE, 'start' if i<2 else 'end')
    for a,b in d['tardios'].values():
        g.punto(94+540*(a+b)/MS, 371, ROJO)
    for i in range(8):
        g.texto(94+108*i, 401, num(i/5,1))
    g.texto(450, 443, 'Inicio previsto → callback (ms)')
    g.guardar('17-distribucion-latencias')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extraer', type=Path, help='Imprimir JSON derivado de los CSV originales')
    args = parser.parse_args()
    if args.extraer:
        print(json.dumps(resumir(args.extraer), indent=2))
    else:
        datos = json.loads(REFERENCIA.read_text())
        d = datos['1000']
        linea_temporal(d)
        frecuencias(datos)
        tardios(d)
        jitter(d)
        distribucion(d)
