"""ROS 2 Humble. Ejecutar en make aula con python3 ensayo_latencia.py."""
import argparse
import csv
import math
import random
import re
import statistics as st
import subprocess
import time
from pathlib import Path

CASOS = {'A': ('cpp', 'py'), 'B': ('cpp', 'cpp'),
         'C': ('py', 'cpp'), 'D': ('py', 'py')}


def guardar(datos, mensaje):
    clave = re.search(r'Hello World:\s*(\d+)', mensaje.msg)
    if clave:
        datos[int(clave[1])] = mensaje.stamp.sec * 10**9 + mensaje.stamp.nanosec


def medir(nodo, rclpy, ejecutables, caso, segundos, carpeta):
    pub, sub = CASOS[caso]
    uid = f'prueba_{time.time_ns()}'
    envio, recepcion = {}, {}
    procesos = []

    def registrar(m):
        if m.name == uid + '_talker':
            guardar(envio, m)
        elif m.name == uid + '_listener':
            guardar(recepcion, m)

    def esperar(t):
        fin = time.monotonic() + t
        while time.monotonic() < fin:
            if any(p.poll() is not None for p in procesos):
                raise RuntimeError('Un nodo terminó antes de tiempo. Revisá ' + str(carpeta))
            rclpy.spin_once(nodo, timeout_sec=0.1)

    from rcl_interfaces.msg import Log
    from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy
    qos = QoSProfile(depth=100, reliability=ReliabilityPolicy.RELIABLE,
                     durability=DurabilityPolicy.VOLATILE)
    lector = nodo.create_subscription(Log, '/rosout', registrar, qos)
    try:
        for lang, rol in ((sub, 'listener'), (pub, 'talker')):
            cmd = [str(ejecutables[lang, rol]), '--ros-args',
                   '-r', '__node:=' + uid + '_' + rol, '-r', 'chatter:=/' + uid]
            with (carpeta / (uid + '_' + rol + '.log')).open('w') as log:
                procesos.append(subprocess.Popen(cmd, stdout=log, stderr=log))
        esperar(4)  # descubrimiento y calentamiento
        inicio = time.time_ns()
        esperar(segundos)
        fin = time.time_ns()
        esperar(0.5)  # dar tiempo para recibir el último registro
    finally:
        for p in procesos:
            if p.poll() is None:
                p.terminate()
        for p in procesos:
            try:
                p.wait(timeout=2)
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()
        nodo.destroy_subscription(lector)
    ids = sorted(i for i in envio.keys() | recepcion.keys()
                 if inicio <= envio.get(i, recepcion.get(i)) < fin)
    return [(i, envio.get(i), recepcion.get(i)) for i in ids]


def resumen(valores):
    v = sorted(valores)
    return [st.mean(v), st.median(v), min(v), max(v), st.pstdev(v),
            v[math.ceil(.95 * len(v)) - 1]]


def informe(series, carpeta):
    medias = {k: st.mean([st.mean(v) for v in rondas]) for k, rondas in series.items()}
    a, b, c, d = (medias[k] for k in 'ABCD')
    print('Medias por caso (ms), con igual peso por repetición')
    for k, m in medias.items():
        print(f'{k}  {" → ".join(CASOS[k])}  {m:.3f}')
    print(f'Cambiar emisor cpp a py:   {((c-b)+(d-a))/2:+.3f} ms')
    print(f'Cambiar receptor cpp a py: {((a-b)+(d-c))/2:+.3f} ms')
    print(f'Diferencia C menos A:     {c-a:+.3f} ms')
    print(f'Interacción D-A-C+B:      {d-a-c+b:+.3f} ms')
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="350">',
           '<rect width="100%" height="100%" fill="#f6f8fc"/>',
           '<g font-family="sans-serif" fill="#142c48">',
           '<text x="26" y="38" font-size="22">Tiempo medio entre registros de /rosout (ms)</text>',
           '<text x="26" y="68">Emisor → receptor · Cada punto representa una repetición</text>']
    escala = 430 / max(.001, max(st.mean(v) for rr in series.values() for v in rr))
    for j, k in enumerate('ABCD'):
        y = 112 + j*61
        w = escala * medias[k]
        label = ' → '.join('C++' if x == 'cpp' else 'Python' for x in CASOS[k])
        svg += [f'<text x="26" y="{y+5}">{k}   {label}</text>',
                f'<rect x="210" y="{y-14}" width="{w}" height="28" rx="5" fill="#74c7c0"/>',
                f'<text x="665" y="{y+5}">{medias[k]:.3f}</text>']
        for v in series[k]:
            svg.append(f'<circle cx="{210+escala*st.mean(v)}" cy="{y}" r="4"/>')
    (carpeta/'comparacion.svg').write_text('\n'.join(svg+['</g></svg>']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--segundos', type=int, default=60)
    parser.add_argument('--repeticiones', type=int, default=3)
    args = parser.parse_args()
    if args.segundos < 5 or args.repeticiones < 1:
        parser.error('Mínimo 5 segundos y una repetición')
    import rclpy
    from ament_index_python.packages import get_package_prefix
    ejecutables = {}
    for lang in ('cpp', 'py'):
        pkg = 'demo_nodes_' + lang
        for rol in ('talker', 'listener'):
            exe = Path(get_package_prefix(pkg)) / 'lib' / pkg / rol
            if not exe.is_file():
                raise FileNotFoundError(exe)
            ejecutables[lang, rol] = exe
    carpeta = Path('latencia_' + str(time.time_ns()))
    carpeta.mkdir()
    print('Resultados:', carpeta.resolve(), flush=True)
    series = {k: [] for k in CASOS}
    rclpy.init()
    nodo = rclpy.create_node('observador_' + str(time.time_ns()), enable_rosout=False)
    try:
        with (carpeta/'muestras.csv').open('w') as f, (carpeta/'resumen.csv').open('w') as g:
            raw, stats = csv.writer(f), csv.writer(g)
            raw.writerow(['ronda','caso','id','emision_ns','recepcion_ns','delta_ms'])
            stats.writerow(['ronda','caso','emisor','receptor','pares','sin_pareja',
                            'media_ms','mediana_ms','min_ms','max_ms','desvio_ms','p95_ms'])
            for ronda in range(1, args.repeticiones+1):
                orden = list(CASOS)
                random.Random(ronda).shuffle(orden)
                for k in orden:
                    print(f'Ronda {ronda}, {k} {CASOS[k]}', flush=True)
                    filas = medir(nodo, rclpy, ejecutables, k, args.segundos, carpeta)
                    v = []
                    for i, t, u in filas:
                        delta = None if None in (t,u) else (u-t)/1e6
                        raw.writerow([ronda,k,i,t,u,delta])
                        if delta is not None:
                            v.append(delta)
                    f.flush()
                    if not v or min(v) < 0:
                        raise RuntimeError('Sin pares o tiempos negativos. Revisá los logs y muestras.csv')
                    stats.writerow([ronda,k,*CASOS[k],len(v),len(filas)-len(v),*resumen(v)])
                    g.flush()
                    series[k].append(v)
                    print(f'{len(v)} pares, {len(filas)-len(v)} sin pareja, media {st.mean(v):.3f} ms')
        informe(series, carpeta)
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
