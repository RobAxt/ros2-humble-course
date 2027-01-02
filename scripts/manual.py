"""Compilá la edición local con Python-Markdown. No necesita JavaScript."""
from pathlib import Path
import os
from html import escape
import re
from urllib.parse import quote
import markdown

raiz = Path(__file__).resolve().parents[1]
docs = raiz / 'docs'
destino_manual = docs / 'Curso-ROS2.html'
clases = sorted((docs / 'clases').glob('*.md'))
assert clases == [docs / f'clases/{i:02}.md' for i in range(15)]
paginas = [raiz / 'README.md', docs / 'CURSO.md', docs / 'nivelacion.md',
           *clases, raiz / 'curso/05_integrador/README.md',
           docs / 'laboratorio.md']
ids = {ruta: f'p{i}' for i, ruta in enumerate(paginas)}
# Mantené los destinos publicados de los anexos aunque cambie su orden.
ids.update({docs / 'entorno.md': 'p21', docs / 'evaluacion.md': 'p22',
            docs / 'soluciones.md': 'p23'})
for numero in ('01', '02'):
    ids[raiz / 'ros2_ws/practicas' / numero / 'README.md'] = f'practica{numero}'
ids[docs / 'CHEATSHEET.md'] = 'cheatsheet'
paginas = list(ids)
salida = ['''<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ROS 2 Humble · Laboratorio de posición</title>
<style>
body{font:17px/1.6 system-ui;margin:auto;max-width:52rem;color:#17314a;padding:0 5%}
h1,h2,h3{line-height:1.2;color:#103c56}a{color:#00685d}
section{padding:2rem 0;border-bottom:3px solid #019782;overflow-wrap:anywhere}
img{max-width:100%;height:auto}figure{margin:1rem 0}figure td:nth-child(2){color:#00554f;background:#e7f6f2}
details{margin:1rem 0;border-left:4px solid #00766c;padding:.6rem 1rem;background:#f1f8f7}
summary{cursor:pointer;font-weight:650;color:#07534f}
summary:focus-visible{outline:3px solid #bc5500}
pre{padding:1rem;background:#102e42;color:white;overflow:auto;border-radius:.5rem}
table{display:block;overflow:auto;border-collapse:collapse}td,th{border:1px solid #99adaf;padding:.5rem}
th{background:#e1f4ee}
th,td{overflow-wrap:normal;vertical-align:top}
#cheatsheet table{font-size:.92rem}
#cheatsheet td:first-child{min-width:7rem}
#cheatsheet td:last-child{min-width:11rem}
#cheatsheet td code{white-space:nowrap}
#p22 tr>:first-child{min-width:5rem}
li{margin-bottom:.5rem}nav{margin-top:2rem}
@media(max-width:32rem){
#p6 figure table{display:table;table-layout:fixed;width:100%;font-size:.88rem}
#p6 figure th,#p6 figure td{padding:.35rem;overflow-wrap:anywhere}
#p6 figure :is(th,td):nth-child(2){width:38%}
}
@media print{section{break-before:page}pre{white-space:pre-wrap;color:black}}
</style><body>''']


def diagrama(match):
    """Tabla accesible sin JavaScript, en el orden de las flechas del original."""
    filas = []
    for linea in match[1].strip().splitlines()[1:]:
        if '->>' in linea:
            origen, destino, mensaje = re.fullmatch(r' *(\w+)->>(\w+): *(.+)', linea).groups()
        else:
            origen, mensaje, destino = re.fullmatch(
                r' *\w+\[([^]]+)\] -->\|([^|]+)\| *\w+\[([^]]+)\]', linea).groups()
        # Las comillas protegen rutas absolutas y caracteres especiales en GitHub.
        origen, destino = origen.strip('"'), destino.strip('"')
        filas.append(f'<tr><td>{escape(origen)}</td><td>→ {escape(mensaje)} →</td>'
                     f'<td>{escape(destino)}</td></tr>')
    assert filas
    return ('<figure><table><thead><tr><th>Origen</th><th>Relación o mensaje</th>'
            '<th>Destino</th></tr></thead><tbody>' + ''.join(filas) + '</tbody></table></figure>')


def enlace(m):
    atributo, destino = m.groups()
    if destino.startswith('#') and f'id="{destino[1:]}"' not in pagina.read_text():
        raise ValueError(f'Ancla local inexistente en {pagina}: {destino}')
    if destino.startswith(('https:', 'http:', '#')):
        return m[0]
    archivo, _, ancla = destino.partition('#')
    ruta = (pagina.parent / archivo).resolve()
    # El README enlaza el propio manual incluso en la primera generación.
    if ruta != destino_manual and not ruta.exists():
        raise FileNotFoundError(ruta)
    if ruta in ids:
        if ancla and f'id="{ancla}"' not in ruta.read_text():
            raise ValueError(f'Ancla inexistente desde {pagina}: {destino}')
        href = '#' + (ancla or ids[ruta])
    else:
        href = quote(os.path.relpath(ruta, docs)) + ('#' + ancla if ancla else '')
    return f'{atributo}="{href}"'


def ejemplo03(match):
    """Insertar en el manual el mismo programa que se ejecuta en el aula."""
    ruta = raiz / 'curso/01_turtlesim/referencias03' / match[1]
    return '```python\n' + ruta.read_text().rstrip() + '\n```'


for pagina in paginas:
    fuente = re.sub(r'```mermaid(.*?)```', diagrama, pagina.read_text(), flags=re.S)
    if pagina == docs / 'soluciones.md':
        fuente = re.sub(r'^<!-- ejemplo03:(\w+\.py) -->$', ejemplo03, fuente, flags=re.M)
    # GitHub procesa Markdown dentro de details. Python-Markdown requiere
    # activar expresamente ese comportamiento para cada bloque.
    fuente = fuente.replace('<details>', '<details markdown="block">')
    html = markdown.markdown(fuente, extensions=['tables', 'fenced_code', 'md_in_html'])
    html = re.sub(r'(href|src)="([^"]+)"', enlace, html)
    salida.append(f'<section id="{ids[pagina]}">{html}<nav><a href="#p1">Índice general ↑</a></nav></section>')
salida.append('</body></html>')
manual = '\n'.join(salida) + '\n'
anclas = re.findall(r' id="([^"]+)"', manual)
assert len(anclas) == len(set(anclas)), 'Anclas duplicadas'
faltantes = set(re.findall(r'href="#([^"]+)"', manual)) - set(anclas)
assert not faltantes, f'Enlaces internos sin destino: {faltantes}'
destino_manual.write_text(manual)
