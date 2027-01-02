"""Pruebas de los dos recorridos. Ejecutar desde el proyecto con python3 scripts/test_manual.py."""
from html.parser import HTMLParser
from pathlib import Path
import re
import json
import xml.etree.ElementTree as ET
import subprocess
import sys
import unittest
from urllib.parse import unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
MANUAL = DOCS / 'Curso-ROS2.html'


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids = []
        self.links = []
        self.images = []
        self.visible = []
        self.all_text = []
        self.depth = self.answers = self.summaries = 0
        self.expanded = False
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])
        if tag == 'img':
            self.images.append(attrs['src'])
        if tag == 'details':
            self.expanded |= 'open' in attrs or self.depth != 0
            self.depth += 1
            self.answers += 1
        if tag == 'summary':
            self.summaries += 1

    def handle_endtag(self, tag):
        if tag == 'details':
            self.depth -= 1

    def handle_data(self, data):
        self.all_text.append(data)
        if not self.depth:
            self.visible.append(data)


class ManualTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {MANUAL: Page(MANUAL.read_text())}
        sources = [ROOT / 'README.md', ROOT / 'TUTOR.md', *DOCS.rglob('*.md'),
                   *(ROOT / 'curso').rglob('*.md'),
                   *(ROOT / 'ros2_ws/practicas' / n / 'README.md' for n in ('01', '02', '03'))]
        for path in sources:
            source = path.read_text().replace('<details>', '<details markdown="block">')
            cls.pages[path] = Page(markdown.markdown(
                source, extensions=['tables', 'fenced_code', 'md_in_html']))

    def test_navigation(self):
        for path, page in self.pages.items():
            with self.subTest(page=path):
                self.assertEqual(len(page.ids), len(set(page.ids)))
                self.assertEqual(page.depth, 0)
                self.assertEqual(page.answers, page.summaries)
                self.assertFalse(page.expanded)
                for link in page.links + page.images:
                    url = urlsplit(link)
                    if url.scheme in ('https', 'http'):
                        self.assertNotIn(link, page.images)
                        continue
                    dest = (path.parent / unquote(url.path)).resolve() if url.path else path
                    self.assertTrue(dest.exists(), link)
                    self.assertTrue(dest.is_relative_to(ROOT), link)
                    self.assertNotIn(dest.name, ('PROGRESS.md', '.env', 'mi_grados.py'))
                    self.assertFalse(any(part.startswith('latencia_') for part in dest.parts))
                    if dest.is_relative_to(ROOT / 'ros2_ws/practicas'):
                        self.assertIn(dest.relative_to(ROOT / 'ros2_ws/practicas').as_posix(), {
                            '01/README.md', '01/entorno.py', '02/README.md', '02/grados.py',
                            '02/analisis_qos.py', '02/ensayo_latencia.py', '02/barrido_frecuencia.py',
                            '03/README.md', '03/01_movimiento.py', '03/02_publicar.py',
                            '03/03_pose.py', '03/03_pose_OOP.py', '03/04_color.py',
                            '03/05_arco.py', '03/05_multinodo.py', '03/06_distancia.py',
                            '03/07_frecuencia.py', '03/08_control_distancia.py',
                        }, link)
                    if url.fragment:
                        self.assertIn(unquote(url.fragment), self.pages[dest].ids, link)

    def test_mapa_recursos(self):
        curso = ROOT / 'curso'
        mapa = curso / 'README.md'
        destinos = set()
        for link in self.pages[mapa].links:
            url = urlsplit(link)
            if url.scheme or not url.path:
                continue
            archivo = (curso / unquote(url.path)).resolve()
            self.assertTrue(archivo.is_file(), link)
            destinos.add(archivo)

        recursos = {p for p in curso.rglob('*') if p.is_file()
                    and p.suffix in {'.md', '.py', '.yaml', '.xacro', '.urdf'}}
        recursos.discard(mapa)
        recursos.update(DOCS / 'clases' / f'{i:02}.md' for i in range(15))
        recursos.update(ROOT / 'ros2_ws/practicas' / n / 'README.md'
                        for n in ('01', '02', '03'))
        self.assertFalse(recursos - destinos, recursos - destinos)
        for origen in (ROOT / 'README.md', DOCS / 'CURSO.md', MANUAL):
            self.assertIn(mapa, {(origen.parent / urlsplit(link).path).resolve()
                                 for link in self.pages[origen].links})

    def test_paths(self):
        for path in [ROOT / 'README.md', DOCS / 'CURSO.md']:
            headings = re.findall(r'^## ([📖🤖].*)$', path.read_text(), re.M)
            self.assertEqual(headings, ['📖 Autodidacta', '🤖 Con asistente de IA'])
        tutor = (ROOT / 'TUTOR.md').read_text()
        for path in [ROOT / 'README.md', DOCS / 'CURSO.md', MANUAL, ROOT / 'TUTOR.md']:
            text = path.read_text()
            self.assertIn('📖 Autodidacta', text)
            self.assertIn('🤖 Con asistente de IA', text)
            self.assertNotRegex(text.lower(), r'asistente del profesor|guía docente|mapadocente|#aula\d\d')
        self.assertNotIn('Cómo usar las fichas', MANUAL.read_text())
        cards = re.split(r'<a id="t(\d\d)"></a>', tutor)
        numbers = [f'{i:02}' for i in range(15)]
        self.assertEqual(cards[1::2], numbers)
        for n, card in zip(numbers, cards[2::2]):
            self.assertIn(f'clases/{n}.md', card)
            self.assertIn('**Avance.**', card)
            if n != '00':
                self.assertGreaterEqual(card.count('Si propone'), 2)
                self.assertIn('**Transferencia.**', card)
                self.assertIn('**Pista y prueba.**', card)

    def test_class_and_answers(self):
        source = DOCS / 'clases/00.md'
        text = source.read_text()
        self.assertEqual(len(re.findall(r'^### \d+ ·', text, re.M)), 16)
        self.assertNotRegex(text.split('### 16 ·')[0].lower(), r'turtle|tortuga|ros2 topic')
        self.assertEqual(len(self.pages[source].images), 30)
        self.assertEqual(self.pages[source].answers, 75)
        self.assertIn('0⁻ s', ''.join(self.pages[source].visible))
        solutions = (DOCS / 'soluciones.md').read_text()
        for i in range(15):
            n = f'{i:02}'
            self.assertIn(f'#sol{n}', (DOCS / f'clases/{n}.md').read_text())
            part = solutions.split(f'id="sol{n}"')[1].split('<a id=')[0]
            self.assertIn('<details>', part)
            self.assertNotRegex(''.join(Page(part).visible), r'Variante y comprobación|Error frecuente|Aceptación')
        rubric = (DOCS / 'evaluacion.md').read_text().split('## Rúbrica de 100 puntos')[1]
        weights = [int(v) for v in re.findall(r'^\| (\d+) \|', rubric, re.M)]
        self.assertEqual(weights, [10, 10, 20, 20, 10, 10, 10, 10])
        self.assertEqual(sum(weights), 100)

    def test_grafos_clase03(self):
        source = self.pages[DOCS / 'clases/03.md']
        section = MANUAL.read_text().split('<section id="p6">', 1)[1].split('</section>', 1)[0]
        for page, base in ((source, '../figuras/'), (Page(section), 'figuras/')):
            self.assertEqual(len(page.images), 7)
            for n, src in enumerate(page.images, 1):
                self.assertRegex(src, rf'^{re.escape(base)}03-{n:02}-[a-z-]+\.webp$')
                self.assertEqual(page.links.count(src), 2)
        images = {(DOCS / 'clases' / src).read_bytes() for src in source.images}
        self.assertEqual(len(images), 7)
        for data in images:
            self.assertEqual(data[8:16], b'WEBPVP8L')
            size = int.from_bytes(data[21:25], 'little')
            self.assertGreaterEqual((size & 0x3fff) + 1, 1520)
            self.assertGreaterEqual(((size >> 14) & 0x3fff) + 1, 750)

    def test_graph_screenshots(self):
        source = self.pages[DOCS / 'clases/02.md']
        section = MANUAL.read_text().split('<section id="p5">', 1)[1].split('</section>', 1)[0]
        for page, base in ((source, '../figuras/'), (Page(section), 'figuras/')):
            self.assertEqual(len(page.images), 17)
            for n, src in enumerate(page.images[:12], 1):
                self.assertRegex(src, rf'^{re.escape(base)}02-{n:02}-[a-z-]+\.webp$')
            self.assertEqual(page.images[12:], [base + '02-' + name + '.svg' for name in (
                '13-linea-temporal', '14-demoras-por-frecuencia', '15-mensajes-tardios',
                '16-jitter-recepcion', '17-distribucion-latencias')])
            for src in page.images:
                self.assertEqual(page.links.count(src), 1)
        self.assertEqual(len({(DOCS / 'clases' / src).read_bytes() for src in source.images}), 17)
        for src in source.images[12:]:
            self.assertEqual(ET.parse(DOCS / 'clases' / src).getroot().tag,
                             '{http://www.w3.org/2000/svg}svg')

    def test_experimental_material(self):
        report = DOCS / 'informes/Demoras-ROS2-Teleoperacion.pdf'
        self.assertTrue(report.read_bytes().startswith(b'%PDF-'))
        for path in (DOCS / 'clases/02.md', DOCS / 'CURSO.md',
                     ROOT / 'ros2_ws/practicas/02/README.md', MANUAL):
            refs = [(path.parent / unquote(urlsplit(h).path)).resolve()
                    for h in self.pages[path].links]
            self.assertEqual(refs.count(report), 3 if path == MANUAL else 1)
        source = ''.join(self.pages[DOCS / 'clases/02.md'].visible)
        self.assertIn('python3 ~/ros2_ws/practicas/02/mi_grados.py', source)
        self.assertNotIn('cp -n /curso/turtlesim/03_pose.py ~/ros2_ws/practicas/02/grados.py', source)
        self.assertNotIn('0,817496', source)
        data = json.loads((DOCS / 'datos/demoras02.json').read_text())['1000']
        self.assertEqual(sum(data['histograma']), 10000)
        self.assertEqual(sum(data['histograma'][1_000_000 // data['ancho']:]), 3)
        self.assertEqual(max(map(sum, data['tardios'].values())), data['total']['maximo'])

    def test_cheatsheet(self):
        for path in (DOCS / 'CHEATSHEET.md', MANUAL):
            page = self.pages[path]
            self.assertEqual(sum(a.startswith('cs-') for a in page.ids), 22)
            for command in ('make aula', 'ros2 node list --no-daemon',
                            'ros2 topic info /turtle1/cmd_vel -v',
                            'ros2 topic echo /turtle1/pose --once',
                            'ros2 bag info experimento_02', 'ros2 topic echo --help'):
                self.assertIn(command, path.read_text())
            self.assertIn('CHEATSHEET.pdf', page.links)
            self.assertIn('figuras/cheatsheet-diagnostico.svg', page.images)
        self.assertIn('cheatsheet', self.pages[MANUAL].ids)
        self.assertTrue((DOCS / 'CHEATSHEET.pdf').read_bytes().startswith(b'%PDF-'))
        ET.parse(DOCS / 'figuras/cheatsheet-diagnostico.svg')

    def test_enlaces_control(self):
        manual = MANUAL.read_text()
        clase = Page(manual.split('<section id="p5">')[1].split('</section>')[0])
        for anchor in ('control00', 'factor00'):
            self.assertIn('00.md#' + anchor, self.pages[DOCS / 'clases/02.md'].links)
            self.assertIn('#' + anchor, clase.links)

    def test_xacro_literal(self):
        # Una etiqueta XML literal debe llegar al lector como texto, incluso en details.
        code = re.search(r'```xml\n(<xacro:arg [^>]+/>)', (DOCS / 'soluciones.md').read_text())
        self.assertIsNotNone(code)
        self.assertIn(code[1], ''.join(self.pages[MANUAL].all_text))

    def test_copias_independientes(self):
        for clase, seleccion in [('03', '01_movimiento,02_publicar,03_pose,04_color'),
                                  ('05', '05_arco,06_distancia,07_frecuencia')]:
            texto = (DOCS / 'clases' / f'{clase}.md').read_text()
            self.assertIn('/curso/turtlesim/{' + seleccion + '}.py', texto)
            self.assertNotIn('/curso/turtlesim/*.py', texto)
            if clase == '03':
                self.assertIn('mktemp -d "$HOME/ros2_ws/practicas/mi03.XXXXXX"', texto)
                self.assertNotIn('cd ~/ros2_ws/practicas/03', texto)

    def test_referencias03_offline(self):
        soluciones = MANUAL.read_text().split('id="sol03"')[1].split('id="sol04"')[0]
        page = Page(soluciones)
        for nombre in ('03_pose_OOP.py', '04_color.py', '08_control_distancia.py'):
            archivo = ROOT / 'curso/turtlesim/referencias03' / nombre
            self.assertIn(archivo.read_text().strip(), ''.join(page.all_text))
            self.assertNotIn(archivo.read_text().strip(), ''.join(page.visible))

    def test_rebuild(self):
        expected = MANUAL.read_bytes()
        subprocess.run([sys.executable, str(ROOT / 'scripts/manual.py')], check=True)
        self.assertEqual(MANUAL.read_bytes(), expected)


if __name__ == '__main__':
    unittest.main()
