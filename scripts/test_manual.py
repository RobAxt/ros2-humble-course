"""Pruebas de los dos recorridos. Ejecutar desde el proyecto con python3 scripts/test_manual.py."""
from html.parser import HTMLParser
from pathlib import Path
import re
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
        if not self.depth:
            self.visible.append(data)


class ManualTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {MANUAL: Page(MANUAL.read_text())}
        sources = [ROOT / 'README.md', ROOT / 'TUTOR.md', *DOCS.rglob('*.md'),
                   *(ROOT / 'curso').rglob('*.md'),
                   *(ROOT / 'ros2_ws/practicas' / n / 'README.md' for n in ('01', '02'))]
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
                    if url.fragment:
                        self.assertIn(unquote(url.fragment), self.pages[dest].ids, link)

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

    def test_rebuild(self):
        expected = MANUAL.read_bytes()
        subprocess.run([sys.executable, str(ROOT / 'scripts/manual.py')], check=True)
        self.assertEqual(MANUAL.read_bytes(), expected)


if __name__ == '__main__':
    unittest.main()
