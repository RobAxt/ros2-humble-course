# Cómo repetir las capturas de rqt_graph de la Clase 03

Este procedimiento es opcional. Para estudiar la [Clase 03](../docs/clases/03.md) alcanza con las imágenes del manual. Si querés investigar cómo se obtuvieron, podés repetir los casos 01 a 06 sin abrir tu aula.

## Preparación en Linux

Necesitás Docker local con permiso para ejecutar contenedores, la imagen del curso `curso-ros2:humble` ya construida y Python 3.10 o posterior con Pillow y soporte WebP. En Ubuntu los paquetes del host son `python3-pil`, `xvfb` (incluye `xvfb-run`), `xauth` y `x11-xkb-utils`. La imagen aporta Humble, TurtleSim, la CLI, Qt, python_qt_binding, rqt_graph y Graphviz. Probado con rqt_graph 1.3.2. Si cambian los nombres de los controles de Qt, revisá la función `ventana`.

Desde la raíz del repositorio, en la PC, comprobá la imagen y elegí una carpeta de salida que todavía no exista.

```bash
docker image inspect curso-ros2:humble --format '{{.Id}}'
python3 scripts/capturas03.py "$HOME/grafos-clase03"
```

Para repetir solo el contraste entre uno y dos lectores, usá otra carpeta.

```bash
python3 scripts/capturas03.py "$HOME/grafos-lectores" --casos 2 3
```

El programa crea una pantalla Xvfb con número automático, sin escucha TCP y con su propia cookie temporal de X11. Cada caso arranca un contenedor efímero sin red externa, con comunicación ROS local en el dominio 25. Solo comparte el socket de esa pantalla, una carpeta temporal y, en lectura, el script y los ejemplos de `curso/01_turtlesim`. No monta el workspace, la pantalla del escritorio ni las prácticas del alumno. La generación del manual no ejecuta el laboratorio.

## Qué cambia durante la captura

| Caso | Configuración | Qué buscar en el registro |
|---|---|---|
| 01–03 | Se adapta en memoria `02_publicar.py`. La espera máxima de lectores pasa de 5 a 45 s y la pausa tras publicar de 0,2 a 45 s. Sigue habiendo como máximo un envío. | Un publicador de `cmd_vel` y sucesivamente cero, uno y dos lectores al sumar `echo` y TurtleSim. |
| 04 | TurtleSim y el lector de pose de la plantilla. | Una salida de pose y un lector. |
| 05 | TurtleSim, lector de color y una muestra roja con `--once --keep-alive 45`. La CLI mantiene el nodo 45 s después de publicar. | Dos publicadores de color y un lector. |
| 06 | Con TurtleSim activo, el programa de `referencias03` espera en `input()` hasta terminar la captura. | Sensor, controlador y supervisor publican en `/rosout` y `/parameter_events`. El filtro del dibujo deja fuera otros nodos. |

Qt selecciona **Nodes/Topics (all)**, aplica los filtros de `CASOS`, refresca y captura la ventana real. Junto a cada WebP sin pérdida queda un registro local de `ros2 node list`, su variante `--all` y `ros2 topic info -v`. Compará los extremos con las flechas antes de usar una toma. Los identificadores de la CLI, la disposición y los tiempos de descubrimiento pueden variar. Si falta un nodo, revisá el registro y repetí ese caso en otra carpeta. Una ventana capturada no garantiza que el descubrimiento haya terminado.

La figura 07 procede del PNG original del laboratorio. Se conserva en [WebP sin pérdida](../docs/figuras/03-07-lazo-cerrado.webp) y queda fuera del generador. Ninguna toma nueva se instala automáticamente en el curso.
