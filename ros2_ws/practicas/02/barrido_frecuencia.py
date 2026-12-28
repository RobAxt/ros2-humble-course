"""Clase 02, ampliación. Ejecutar dentro de make aula con Python 3.10 y ROS 2 Humble.
Dos procesos locales, reloj monotónico común. No publica órdenes de movimiento.
"""
import argparse
import csv
import math
import multiprocessing as mp
import os
import statistics
import time
from pathlib import Path

NS = 1_000_000_000
ahora = time.monotonic_ns


def qos():
    from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy, HistoryPolicy
    return QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=100,
                      reliability=ReliabilityPolicy.RELIABLE,
                      durability=DurabilityPolicy.VOLATILE)


def receptor(tema, destino, fin):
    import rclpy
    from std_msgs.msg import Int64MultiArray
    rclpy.init(args=[])
    nodo = rclpy.create_node('rx_' + str(os.getpid()), enable_rosout=False)
    recibidos = []

    def recibir(msg):
        t = ahora()
        if len(msg.data) == 2 and msg.data[0] >= 0:
            recibidos.append((msg.data[0], t))

    nodo.create_subscription(Int64MultiArray, tema, recibir, qos())
    try:
        while not fin.is_set():
            rclpy.spin_once(nodo, timeout_sec=0.05)
        hasta = ahora() + NS
        while ahora() < hasta:
            rclpy.spin_once(nodo, timeout_sec=0.02)
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()
    with destino.open('w', newline='') as archivo:
        csv.writer(archivo).writerows(recibidos)


def medir(hz, segundos, carpeta, caso):
    import rclpy
    from std_msgs.msg import Int64MultiArray
    ctx = mp.get_context('spawn')
    fin = ctx.Event()
    tema = '/laboratorio_frecuencia_' + str(ahora())
    destino = carpeta / (caso + '_rx.csv')
    hijo = ctx.Process(target=receptor, args=(tema, destino, fin))
    rclpy.init(args=[])
    nodo = rclpy.create_node('tx_' + str(os.getpid()), enable_rosout=False)
    pub = nodo.create_publisher(Int64MultiArray, tema, qos())
    enviados = []
    periodo = round(NS / hz)
    total = round(segundos * NS / periodo)
    mensaje = Int64MultiArray(data=[-1, 0])
    hijo.start()
    try:
        limite = ahora() + 15 * NS
        while pub.get_subscription_count() == 0:
            if not hijo.is_alive() or ahora() > limite:
                raise RuntimeError('El emisor no descubrió al receptor en 15 s.')
            rclpy.spin_once(nodo, timeout_sec=0.05)
        # Calentamiento. Los mensajes negativos se excluyen de las métricas.
        inicio = ahora() + 2 * NS
        cierre = inicio + total * periodo
        ultimo = -1

        def publicar():
            nonlocal ultimo
            t = ahora()
            if t >= cierre:
                return
            if t < inicio:
                pub.publish(mensaje)
                return
            # Un solo envío por intervalo. No fabricar ráfagas para compensar atrasos.
            i = (t - inicio) // periodo
            if i <= ultimo:
                return
            ultimo = i
            mensaje.data[0] = i
            marca = ahora()
            mensaje.data[1] = marca
            pub.publish(mensaje)
            enviados.append((i, marca))

        nodo.create_timer(periodo / NS, publicar)
        while ahora() < cierre:
            rclpy.spin_once(nodo, timeout_sec=0.05)
        time.sleep(0.5)
    finally:
        fin.set()
        hijo.join(6)
        if hijo.is_alive():
            hijo.terminate()
            hijo.join(2)
        nodo.destroy_node()
        rclpy.try_shutdown()
    if hijo.exitcode != 0:
        raise RuntimeError('El receptor terminó con error. Revisá la consola.')
    with destino.open() as archivo:
        pares = [(int(i), int(t)) for i, t in csv.reader(archivo)]
    return analizar(inicio, periodo, total, enviados, pares, carpeta / (caso + '.csv'))


def analizar(inicio, periodo, total, enviados, pares, salida):
    tx = dict(enviados)
    rx = {}
    for i, t in pares:
        rx.setdefault(i, t)
    deltas, tarde = [], 0
    with salida.open('w', newline='') as archivo:
        w = csv.writer(archivo)
        w.writerow(['intervalo','previsto_ns','envio_ns','callback_ns',
                    'atraso_emisor_ms','envio_a_callback_ms','total_ms','estado'])
        for i in range(total):
            previsto = inicio + i * periodo
            a, b = tx.get(i), rx.get(i)
            atraso = (a-previsto)/1e6 if a is not None else ''
            delta = duracion = ''
            if a is None:
                estado = 'sin_envio'
            elif b is None:
                estado = 'sin_recepcion'
            else:
                delta = (b-a)/1e6
                duracion = (b-previsto)/1e6
                deltas.append(delta)
                fuera = b >= previsto + periodo
                tarde += int(fuera)
                estado = 'tarde' if fuera else 'en_plazo'
            w.writerow([i, previsto, a, b, atraso, delta, duracion, estado])
    if not deltas:
        raise RuntimeError('No se recibieron pares. Revisá ' + str(salida))
    v = sorted(deltas)
    t = total * periodo / NS
    return dict(hz_objetivo=round(NS/periodo,3), periodo_ms=periodo/1e6,
                hz_emision=round(len(tx)/t,2), previstos=total, enviados=len(tx),
                recibidos=len(v), sin_envio=total-len(tx), sin_recepcion=len(tx)-len(v),
                repetidos=len(pares)-len(rx), media_ms=round(statistics.mean(v),4),
                p95_ms=round(v[math.ceil(.95*len(v))-1],4), max_ms=round(max(v),4),
                tarde=tarde, en_plazo_pct=round(100*(len(v)-tarde)/total,3))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--hz', nargs='+', type=int, default=[10, 50, 100, 200, 500, 1000])
    ap.add_argument('--segundos', type=int, default=15)
    ap.add_argument('--rondas', type=int, default=1)
    a = ap.parse_args()
    if min(a.hz)<1 or max(a.hz)>2000 or not 1<=a.segundos<=300 or a.rondas<1:
        ap.error('Usá 1 a 2000 Hz, 1 a 300 segundos y al menos una ronda.')
    carpeta = Path('latencia_frecuencia_' + str(time.time_ns()))
    carpeta.mkdir()
    print('Resultados:', carpeta.resolve(), flush=True)
    with (carpeta/'resumen.csv').open('w', newline='') as archivo:
        w = None
        for ronda in range(1, a.rondas+1):
            for j,hz in enumerate(a.hz, 1):
                caso = f'r{ronda}_{j}_{hz}Hz'
                print(caso, flush=True)
                r = dict(ronda=ronda, **medir(hz,a.segundos,carpeta,caso))
                if w is None:
                    w = csv.DictWriter(archivo, fieldnames=list(r))
                    w.writeheader()
                w.writerow(r)
                archivo.flush()
                print('  {hz_emision} Hz reales | P95 {p95_ms} ms | máximo {max_ms} ms'
                      ' | sin envío {sin_envio} | sin recepción {sin_recepcion}'
                      ' | tarde {tarde} | en plazo {en_plazo_pct}%'.format(**r), flush=True)


if __name__ == '__main__':
    main()
