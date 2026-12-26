# Prácticas de ROS 2 Humble

Empezá con las [clases 1 y 2](../docs/CURSO.md) en la PC. Dentro de `make aula`, usá `cat ~/curso/01_turtlesim/README.md` para seguir la primera práctica de Python.

Los números indican el orden de las prácticas. Una práctica puede ocupar varias clases.

| Carpeta | Cuándo usarla | Qué vas a hacer |
|---|---|---|
| [01_turtlesim](01_turtlesim/README.md) | Clases 1 a 4 | Construir una orden, mover la tortuga, leer posición y color, dibujar un arco y medir distancia. |
| [02_telemetria](02_telemetria/pulso.py) | Clases 3 y 4 | Incorporar un publicador periódico al paquete pulso_aula. |
| [03_modelo](03_modelo/) | Clases 6, 8 y 9 | Relacionar un modelo URDF con sus marcos de referencia. En el aula ejecutá `ros2 launch /curso/03_modelo/modelo.launch.py`. |
| [04_supervision](04_supervision/) | Clase 10 | Detectar pérdida de datos y proximidad al borde. En la PC usá `make pruebas` y `make monitor`. |
| [05_integrador](05_integrador/README.md) | Cierre | Seguir cuatro puntos con realimentación. Abrí `make sim` y ejecutá `make integrador` en otra terminal de la PC. |

## Material de apoyo

- [Instrumentación](anexos/instrumentacion/README.md) contiene ejercicios opcionales de Python, motores y adquisición de datos.
- [Bitácora](plantillas/bitacora.md) sirve para registrar mediciones. Copiala una vez desde el aula con `cp -n ~/curso/plantillas/bitacora.md ~/ros2_ws/bitacora.md`.

El material de ~/curso es de solo lectura. Editá tus copias en ~/ros2_ws/src. Los registros personales pueden quedar en ~/ros2_ws fuera de src.
