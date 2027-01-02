"""Capturas 01–06 de la Clase 03. Ver scripts/capturas03.md."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile
import os

SCRIPT = Path(__file__).resolve()
CMD = '/turtle1/cmd_vel'
CLI = '/_ros2cli_[0-9]+'
# Nombre de salida, filtro de nodos y tópicos de rqt_graph.
CASOS = {
    1: ('sin-lectores', '/primera_orden', CMD),
    2: ('observador', f'/primera_orden,{CLI}', CMD),
    3: ('dos-lectores', f'/primera_orden,{CLI},/turtlesim', CMD),
    4: ('lector-pose', '/turtlesim,/lector_pose', '/turtle1/pose'),
    5: ('dos-colores', f'/turtlesim,{CLI},/lector_color', '/turtle1/color_sensor'),
    6: ('multinodo', '/sensor,/controlador,/supervisor', '/rosout,/parameter_events'),
}


def ventana(numero):
    from python_qt_binding.QtCore import QTimer
    from python_qt_binding.QtWidgets import (
        QApplication, QCheckBox, QComboBox, QLineEdit, QMainWindow, QPushButton)
    from rqt_graph.main import main

    _, nodos, topicos = CASOS[numero]
    ejecutar = QApplication.exec_

    def iniciar(app):
        def configurar():
            w = next(v for v in app.topLevelWidgets() if isinstance(v, QMainWindow))
            w.resize(1560, 780)
            for nombre in ('dead_sinks', 'leaf_topics', 'quiet', 'hide_dynamic_reconfigure'):
                w.findChild(QCheckBox, nombre + '_check_box').setChecked(False)
            w.findChild(QLineEdit, 'filter_line_edit').setText(nodos)
            w.findChild(QLineEdit, 'topic_filter_line_edit').setText(topicos)
            w.findChild(QComboBox, 'graph_type_combo_box').setCurrentIndex(2)
            refrescar = w.findChild(QPushButton, 'refresh_graph_push_button')
            QTimer.singleShot(1200, refrescar.click)

            def guardar():
                if not w.grab().save('/tmp/grafo.png'):
                    raise RuntimeError('No se pudo guardar la ventana')
                w.close()

            QTimer.singleShot(3800, guardar)

        QTimer.singleShot(2600, configurar)
        return ejecutar()

    # El lanzador de rqt crea su propia aplicación. Programamos los controles
    # cuando entra al bucle Qt, sin intervenir en el descubrimiento ni el dibujo.
    QApplication.exec_ = iniciar
    sys.argv = [str(SCRIPT)]
    main()


def ensayo(numero):
    from time import sleep

    def lanzar(*args, **kwargs):
        return subprocess.Popen(args, stdout=subprocess.DEVNULL, **kwargs)

    # Cada ensayo vive en su propio contenedor efímero.
    if numero >= 3:
        lanzar('ros2', 'run', 'turtlesim', 'turtlesim_node')
    if numero in (2, 3):
        lanzar('ros2', 'topic', 'echo', CMD, 'geometry_msgs/msg/Twist')
    sleep(1)
    if numero <= 3:
        fuente = Path('02_publicar.py').read_text()
        for antes, despues in [('monotonic() + 5', 'monotonic() + 45'),
                               ('time.sleep(0.2)', 'time.sleep(45)')]:
            if fuente.count(antes) != 1:
                raise ValueError('Revisá la plantilla de publicación')
            fuente = fuente.replace(antes, despues)
        lanzar('python3', '-c', fuente)
    elif numero == 4:
        lanzar('python3', '03_pose.py')
    elif numero == 5:
        lanzar('python3', '04_color.py')
        sleep(1)
        lanzar('ros2', 'topic', 'pub', '--once', '--keep-alive', '45',
               '/turtle1/color_sensor', 'turtlesim/msg/Color', '{r: 255, g: 0, b: 0}')
    else:
        espera = lanzar('python3', 'referencias03/06_multinodo.py', stdin=subprocess.PIPE)
    sleep(2)
    gui = subprocess.Popen(['python3', str(SCRIPT), 'qt', str(numero)])
    sleep(3)
    for opciones in ([], ['--all']):
        subprocess.run(['ros2', 'node', 'list', *opciones], check=True, timeout=8)
    for tema in CASOS[numero][2].split(','):
        print(tema, flush=True)
        subprocess.run(['ros2', 'topic', 'info', tema, '-v'], check=True, timeout=8)
    if gui.wait(timeout=15):
        raise RuntimeError('Error al cerrar rqt_graph')
    if numero == 6:
        espera.communicate(b'\n', timeout=5)
    Path('/salida/grafo.png').write_bytes(Path('/tmp/grafo.png').read_bytes())


def capturar(destino, numeros):
    from PIL import Image

    display = os.environ['DISPLAY']
    socket = '/tmp/.X11-unix/X' + display.lstrip(':')
    with tempfile.TemporaryDirectory() as carpeta:
        tmp = Path(carpeta)
        auth = tmp / 'auth'
        auth.touch(mode=0o600)
        # La cookie de esta pantalla debe funcionar también con el hostname de Docker.
        cookie = subprocess.check_output(['xauth', 'nlist', display])
        subprocess.run(['xauth', '-f', auth, 'nmerge', '-'], input=b'ffff' + cookie[4:], check=True)
        for n in numeros:
            base = destino / f'03-{n:02}-{CASOS[n][0]}'
            print(base, flush=True)
            with base.with_suffix('.log').open('w') as log:
                subprocess.run([
                    'docker', 'run', '--rm', '--pull=never', '--network', 'none',
                    '--user', f'{os.getuid()}:{os.getgid()}', '-e', 'DISPLAY',
                    '-e', 'HOME=/tmp', '-e', 'XAUTHORITY=/salida/auth',
                    '-e', 'ROS_DOMAIN_ID=25', '-e', 'ROS_LOCALHOST_ONLY=1',
                    '--mount', f'type=bind,src={socket},dst={socket},readonly',
                    '-v', f'{SCRIPT}:/capturas.py:ro', '-v', f'{tmp}:/salida',
                    '-v', f'{SCRIPT.parents[1]}/curso/01_turtlesim:/ejemplos:ro',
                    '-w', '/ejemplos', 'curso-ros2:humble', 'timeout', '50',
                    'python3', '/capturas.py', 'ensayo', str(n)], stdout=log, check=True)
            png = tmp / 'grafo.png'
            with Image.open(png) as imagen:
                imagen.save(base.with_suffix('.webp'), lossless=True, method=6)
            png.unlink()


def host():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destino', type=Path, help='directorio nuevo para WebP y registros')
    parser.add_argument('--casos', nargs='+', type=int, choices=CASOS, default=list(CASOS))
    args = parser.parse_args()
    args.destino.mkdir()
    subprocess.run(['xvfb-run', '-a', '-s', '-screen 0 1800x1000x24 -nolisten tcp',
                    sys.executable, SCRIPT, 'x11', args.destino.resolve(),
                    *map(str, args.casos)], check=True)


if __name__ == '__main__':
    if SCRIPT == Path('/capturas.py'):
        {'qt': ventana, 'ensayo': ensayo}[sys.argv[1]](int(sys.argv[2]))
    elif sys.argv[1:2] == ['x11'] and len(sys.argv) > 3 and sys.argv[2].startswith('/'):
        capturar(Path(sys.argv[2]), map(int, sys.argv[3:]))
    else:
        host()
