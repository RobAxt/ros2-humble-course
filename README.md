# ROS 2 Humble desde cero

¿Cómo podemos garantizar que un robot se desplace 3 metros? ¿Qué hacés si deja de informar su posición?

En este curso vas a programar en Python una tortuga simulada, guiarla por cuatro puntos y comprobar con mediciones cuándo llega y cuándo debe frenar. Podés empezar sin experiencia en robótica, sin robot físico y sin instalar nada.

## [Empezá acá · Clase 00 — ¿Cómo sabemos que un robot se movió?](docs/clases/00.md)

1. **Hoy** necesitás papel o un editor. Proponé una solución, ponela a prueba con mediciones y comparala con las respuestas desplegables. La ruta esencial lleva 120 min y 30 min de trabajo autónomo. La ampliación de base suma 3 h opcionales. En la misma guía podés elegir talleres de matemática, control, instrumentación, comunicaciones y software.
2. **En la [clase 01](docs/clases/01.md)** prepará la computadora y comprobá dónde se guardan tus archivos.
3. **En la [clase 02](docs/clases/02.md)** mové la tortuga con las flechas y observá qué mensajes circulan.

Al pie de cada clase, elegí **Siguiente** para continuar. Si preferís leer sin conexión, abrí [el manual HTML](docs/Curso-ROS2.html) en el navegador. Conservá las carpetas juntas para acceder a los ejemplos.

| Recorrido | Cuándo elegirlo |
|---|---|
| 🟢 [Nivelación opcional](docs/nivelacion.md) | Si querés repasar Python, terminal o Git. |
| 🔵 [Índice de las 15 clases](docs/CURSO.md) | El curso principal dura 30 horas, más unas 18 de práctica autónoma. |
| 🟣 [Laboratorios opcionales](docs/laboratorio.md) | Si querés profundizar en comunicaciones y análisis de datos. |

## Cómo obtener el material

**Si ya tenés esta carpeta**, seguí con la clase 00. Si recibiste un ZIP, extraelo completo antes de abrir el manual.

Si usás Git, ejecutá estas órdenes en una terminal de la PC para descargar la versión publicada.

```bash
git clone https://github.com/RobAxt/ros2-humble-course.git
cd ros2-humble-course
```

Para las prácticas necesitás Python básico, Ubuntu, Make, Docker y Compose. El escritorio requiere además X11 o XWayland, xauth y acceso gráfico. También hay una [modalidad de consola](docs/entorno.md). La primera prueba de diez minutos forma parte de la clase 02 de dos horas.

La carpeta que contiene este README y el archivo `Makefile` se llama **raíz del proyecto**. Desde ahí vas a ejecutar las órdenes que empiezan con `make`.

Si ya preparaste la PC, probá la [primera experiencia de diez minutos](docs/clases/02.md). Para la primera instalación seguí la [clase 01](docs/clases/01.md).

## Dónde encontrar cada cosa

- **docs/clases** contiene las guías en orden. El resto de docs reúne material de consulta.
- **[curso](curso/README.md)** contiene los ejemplos originales que vas a copiar. Sus números identifican carpetas de recursos.
- **ros2_ws** es el espacio de trabajo. Guardá tus ejercicios en `ros2_ws/practicas`. En `ros2_ws/src` están los paquetes que vas a compilar.

[Preparación y diagnóstico](docs/entorno.md) · [Comandos](docs/ayuda.txt) · [Guía docente y evaluación](docs/docente.md)
