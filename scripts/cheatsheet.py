"""Convierte las tablas y ejemplos de CHEATSHEET.md a cuatro hojas A4 y un árbol SVG."""
from html import escape
from io import BytesIO
from pathlib import Path
import re
import textwrap

import cairo

DOCS = Path(__file__).resolve().parents[1] / 'docs'
SOURCE = (DOCS / 'CHEATSHEET.md').read_text()
SECTIONS = re.split(r'^## \d+ · ', SOURCE, flags=re.M)
WIDTH, HEIGHT = 210 * 72 / 25.4, 297 * 72 / 25.4
LEFT, RIGHT = 28, WIDTH - 28
INK, TEAL, LIGHT, WARN = '142f46', '00665d', 'e8f2f1', '853511'


def rows(n):
    """Las filas se separan por barras con espacios. Las tuberías van en bloques."""
    return [line[2:-2].split(' | ') for line in SECTIONS[n].splitlines()
            if line.startswith('| ') and line.endswith(' |')]


def commands(n):
    return [(r[0].replace('⚠️ ', '! '), r[1][1:-1]) for r in rows(n)
            if re.fullmatch(r'`[^`]+`', r[1]) and not r[0].startswith('`')]


def example(n, lang='bash', index=0):
    return re.findall(r'```'+lang+r'\n(.*?)```', SECTIONS[n], re.S)[index].rstrip()


def diagnostic_tree():
    steps = [r for r in rows(22) if r[0].isdigit()]
    assert len(steps) == 10
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="984" '
           'viewBox="0 0 960 984" role="img" aria-labelledby="title desc">',
           '<title id="title">No recibo mensajes de un tópico</title>',
           '<desc id="desc">Sí lleva a la pregunta siguiente. No lleva a la comprobación '
           'de la derecha. Después repetí la pregunta.</desc>',
           '<rect width="960" height="984" fill="white"/>',
           '<g font-family="DejaVu Sans, sans-serif" fill="#142f46">']

    def label(x, y, text, size=17, bold=False):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}">'
                   f'{escape(text)}</text>')

    label(24, 37, 'No recibo mensajes de un tópico', 26, True)
    label(24, 67, 'SÍ  ↓   Seguí al próximo paso', 18, True)
    label(484, 67, 'NO  →   Revisá y repetí el paso', 18, True)
    for i, question, action in steps:
        y = 112 + (int(i)-1)*84
        svg.append(f'<rect x="22" y="{y-30}" rx="7" width="378" height="60" fill="#e8f2f1"/>'
                   f'<path d="M405 {y}h62m-9 -6 9 6 -9 6M45 {y+31}v20m-6 -7 6 7 6 -7" '
                   'stroke="#00665d" stroke-width="2" fill="none"/>')
        label(36, y+6, i, 16, True)
        label(420, y-7, 'NO', 13, True)
        label(58, y+47, 'SÍ', 13, True)
        for x, text, limit in [(72, question, 33), (484, action, 49)]:
            clean = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', text).replace('`', '')
            lines = textwrap.wrap(clean, limit, break_long_words=False)
            for j, line in enumerate(lines):
                label(x, y+6+21*j-10.5*(len(lines)-1), line, 16)
    label(23, 961, 'Si el callback recibe el dato, revisá unidades, antigüedad y filtros de la aplicación.', 18, True)
    svg.append('</g></svg>')
    (DOCS / 'figuras/cheatsheet-diagnostico.svg').write_text('\n'.join(svg)+'\n')


class Sheet:
    def __init__(self, pdf):
        self.ctx = cairo.Context(pdf)
        self.y = 0

    def color(self, color):
        self.ctx.set_source_rgb(*(c/255 for c in bytes.fromhex(color)))

    def rect(self, x, y, w, h, color):
        self.color(color)
        self.ctx.rectangle(x, y, w, h)
        self.ctx.fill()

    def text(self, x, y, value, size=9.4, mono=False, bold=False, color=INK, end=RIGHT):
        c = self.ctx
        c.select_font_face('DejaVu Sans Mono' if mono else 'DejaVu Sans',
                           cairo.FONT_SLANT_NORMAL,
                           cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(size)
        self.color(color)
        if x+c.text_extents(value).x_advance > end+0.5:
            raise ValueError(f'Texto fuera de columna: {value}')
        c.move_to(x, y)
        c.show_text(value)

    def start(self, page, title):
        self.rect(LEFT, 24, 6, 39, TEAL)
        self.text(LEFT+15, 35, 'ROS 2 HUMBLE   /   CHEAT SHEET', 10, bold=True, color=TEAL)
        self.text(LEFT+15, 59, title, 18, bold=True)
        self.text(RIGHT-46, 46, f'0{page} / 04', 10, bold=True)
        self.rect(LEFT, 801, RIGHT-LEFT, 1, INK)
        self.text(LEFT, 817, 'github.com/RobAxt/ros2-humble-course', 9, bold=True)
        self.text(350, 817, 'Edición 2026-12   /   Clases 00–02', 9)
        self.y = 74

    def group(self, label):
        self.y += 5
        self.rect(LEFT, self.y, RIGHT-LEFT, 18, LIGHT)
        self.text(LEFT+6, self.y+12.5, label, 10, bold=True, color=TEAL)
        self.y += 21

    def note(self, message, warn=False):
        self.text(LEFT+4, self.y+10, message, 9.2, bold=warn, color=WARN if warn else INK)
        self.y += 14

    def pair(self, label, cmd):
        # Cmd extenso: conservar una línea copiable, o una continuación de Bash.
        span = len(cmd)*9.2*0.603
        if span > RIGHT-LEFT-145:
            self.note(label)
            if span > RIGHT-LEFT-6:
                a, b = cmd.rsplit(' "', 1)
                cmd = a+' \\\n  "'+b
            self.code(cmd)
        else:
            self.text(LEFT+5, self.y+10, label, 9.1, end=LEFT+143)
            self.text(LEFT+145, self.y+10, cmd, 9.2, mono=True)
            self.y += 13.5

    def section(self, n, title, selected=None):
        self.group(title)
        entries = commands(n)
        for i, pair in enumerate(entries):
            if selected is None or i in selected:
                self.pair(*pair)

    def code(self, block):
        for line in block.splitlines():
            self.text(LEFT+5, self.y+10, line, 9.2, mono=True)
            self.y += 13

    def finish(self):
        if self.y > 796:
            raise ValueError(f'Exceso vertical: {self.y}')
        self.ctx.show_page()


def generate():
    buffer = BytesIO()
    pdf = cairo.PDFSurface(buffer, WIDTH, HEIGHT)
    pdf.set_metadata(cairo.PDF_METADATA_TITLE, 'ROS 2 Humble — Cheat Sheet')
    pdf.set_metadata(cairo.PDF_METADATA_CREATE_DATE, '2026-12-27T00:00:00Z')
    p = Sheet(pdf)
    p.start(1, 'Entorno, Docker y descubrimiento')
    p.note('HOST = PC, raíz del proyecto.  AULA = Bash en el contenedor.  ! = modifica el estado.')
    p.section(1, '01    HOST   /   Recuperar el laboratorio')
    p.note('! Recrear reemplaza el contenedor. Guardá tu trabajo en el montaje ~/ros2_ws.', True)
    p.note('Consultas A   ·   Simulador B   ·   Mando C   ·   Grafo D   ·   Observador E   ·   Auxiliar F si A escucha.')
    p.section(2, '02    HOST y AULA   /   Comparar los intérpretes', [0,1,6,7,8])
    p.code(example(2))
    p.section(3, '03    AULA   /   Cargar la base y luego el proyecto compilado', [0,1,3,4,5])
    p.note('Aula esperada: humble, 25, 1. Cada terminal tiene su entorno. /curso es de solo lectura.')
    p.section(4, '04    AULA   /   Localizar paquetes', [0,1,4,5])
    p.section(5, '05    AULA   /   Identificar participantes')
    p.section(6, '06    AULA   /   Auxiliar de consultas. Intervení solo en tu laboratorio.')
    p.finish()

    p.start(2, 'Tópicos, interfaces y tráfico')
    p.note('AULA   /   Un publicador y un lector visibles no prueban compatibilidad ni entrega.')
    p.section(7, '01    ¿Quién publica y quién recibe?   /   -v muestra nodo, extremo y QoS')
    p.section(8, '02    Escuchar   /   echo agrega un suscriptor. Ctrl+C cierra la escucha.')
    p.section(9, '03    Estructura del mensaje', [1,2,3,4,9])
    p.section(10, '04    Medir en la suscripción de la herramienta', [0,1,2])
    p.note('T = 1000 / Hz en ms. 62,5 Hz equivalen a 16 ms. Con 24 bytes, unos 1.500 bytes/s.')
    p.note('delay necesita header.stamp y relojes compatibles. Pose no tiene cabecera.')
    p.section(11, '05    ! Solo TurtleSim aislado   /   Verificá receptores y cerrá el mando antes de publicar.')
    p.note('Ctrl+C termina la repetición. Para solicitar parada, enviá cero y verificá la pose.', True)
    p.finish()

    p.start(3, 'TurtleSim, servicios, QoS y ROS Bag')
    p.note('AULA   /   Solo TurtleSim aislado. Abrí cada programa en una terminal distinta.')
    p.section(12, '01    ! Simulador y mando')
    for topic, tipo, uso in rows(12)[-3:]:
        p.pair(uso.split('.')[0], topic.strip('`')+'   '+tipo.strip('`'))
    p.note('x e y globales. linear.x sigue la nariz. angular.z positivo gira a la izquierda. Ángulos en rad.')
    p.section(13, '02    Servicios   /   ! clear borra los trazos. reset también recrea la tortuga.')
    p.group('03    QoS   /   Compará lo ofrecido con lo solicitado, una política por vez.')
    for i, policy in enumerate(['Reliability','Durability']):
        x = LEFT+270*i
        p.text(x+5, p.y+11, policy+'   /   Ofrece ↓   Pide →', 9.3, bold=True)
        data = rows(15)
        start = next(j for j, row in enumerate(data) if row[0].startswith('Ofrece')
                     and row[1] == ('best_effort' if i == 0 else 'volatile'))
        for j, line in enumerate(data[start:start+3]):
            for k, cell in enumerate(line):
                if not j and not k:
                    continue
                p.text(x+[5,100,177][k], p.y+27+14*j, cell, 9, bold=not k or not j)
    p.y += 66
    p.note('Ver nombres con historial disponible de escritores compatibles en /rosout')
    p.code(example(15))
    p.section(14, '04    ! Guardar y reproducir   /   Elegí un nombre nuevo. Ctrl+C finaliza la grabación.')
    p.note('! Reproducir puede activar receptores. Aislá el ensayo y excluí actuadores.', True)
    p.note('info muestra tipos, duración y conteos. Reproducir una pose no simula la física.')
    p.section(16, '05    Abrir herramientas gráficas')
    p.finish()

    p.start(4, 'Python, workspace y diagnóstico')
    p.section(17, '01    AULA   /   Elegí una compilación. Cargá el resultado en cada sesión.')
    p.section(18, '02    PYTHON   /   Fragmentos de API. Definí tipos, datos y funciones antes de usarlos.')
    p.note('Suscripción: tipo, canal, función sin invocar y profundidad de cola. No es una frecuencia.')
    p.group('03    AULA   /   Capturar sin buffer. ! La redirección reemplaza el archivo.')
    p.code(example(19))
    p.code(example(19,index=1))
    p.note('El código 124 suele indicar que se agotó el plazo de timeout.')
    p.group('04    Sin mensajes   /   Al primer problema, corregí y repetí antes de avanzar.')
    for n, question, action in rows(22)[1:]:
        p.text(LEFT+4, p.y+10, n+'. '+question, 9, bold=True, end=LEFT+215)
        action = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', action).replace('`','')
        p.text(LEFT+216, p.y+10, action, 9, mono=True)
        p.y += 16
    p.section(20, '05    AULA   /   En ~/ros2_ws/practicas/02. Consultá los requisitos en su README.')
    p.finish()
    pdf.finish()
    (DOCS / 'CHEATSHEET.pdf').write_bytes(buffer.getvalue())


if __name__ == '__main__':
    diagnostic_tree()
    generate()
