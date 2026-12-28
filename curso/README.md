# Recursos del curso

Empezá por la [clase 00](../docs/clases/00.md) y seguí el [índice de clases](../docs/CURSO.md). Los números de carpeta identifican grupos de archivos. La columna central indica en qué clases se usan.

| Carpeta | Cuándo usarla | Qué vas a hacer |
|---|---|---|
| [01_turtlesim](01_turtlesim/README.md) | Clases 02, 03 y 05 | Construir una orden, mover la tortuga, leer posición y color, dibujar un arco y medir distancia. |
| [02_telemetria](02_telemetria/) | Clases 04, 06 a 08 | Empaquetar pulso.py, publicar Medida y lanzar dos sensores y ensayar lectores tardíos con [historia.py](02_telemetria/historia.py). |
| [03_modelo](03_modelo/) | Clases 10 a 12 | Relacionar un modelo URDF con sus marcos de referencia. En el aula ejecutá `ros2 launch /curso/03_modelo/modelo.launch.py`. |
| [04_supervision](04_supervision/) | Clase 14 | Detectar pérdida de datos y proximidad al borde. En la PC usá `make pruebas` y `make monitor`. |
| [control_x](control_x/comparar.py) | Clase 13 | Comparar mando por tiempo y control proporcional sobre X. |
| [05_integrador](05_integrador/README.md) | Clase 14 | Completar la [plantilla](plantillas/ley.py). |

## Material de apoyo

- [Instrumentación](anexos/instrumentacion/README.md) contiene ejercicios opcionales de Python, motores y adquisición de datos.
- [Bitácora](plantillas/bitacora.md) sirve para registrar mediciones. Copiala una vez desde el aula con `cp -n ~/curso/plantillas/bitacora.md ~/ros2_ws/bitacora.md`.

El material de ~/curso es de solo lectura. En `~/ros2_ws/practicas` tenés las guías de [01](../ros2_ws/practicas/01/README.md) y [02](../ros2_ws/practicas/02/README.md). Editá tus copias con nombres propios. Los registros personales pueden quedar en ~/ros2_ws fuera de src.
