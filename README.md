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

## 🤖 Estudiar con un asistente de inteligencia artificial

**Estudiante** · [Recorrido autónomo](docs/CURSO.md) · [Evaluación](docs/evaluacion.md). Sin IA, leé la clase, anotá una predicción, hacé la prueba y contrastá tu respuesta con la explicación. Guardá tus observaciones en la [bitácora](curso/plantillas/bitacora.md).

**Profesor** · [Tengo 20 minutos para preparar la clase](docs/docente.md) · [Soluciones y variantes](docs/soluciones.md) · [Rúbrica](docs/evaluacion.md#rubrica). Para conducir la primera clase abrí directamente la [ficha 00](docs/docente.md#aula00).

**Con IA** · [TUTOR.md](TUTOR.md) funciona como instrucciones para el asistente que elijas. No requiere instalar un chatbot ni contratar una API. Pedile que lo lea explícitamente. Si no puede abrir el repositorio, adjuntá o pegá el tutor y los materiales mencionados en el pedido. Compartí solo evidencias anonimizadas. Elegí un ejemplo y copialo en tu conversación.

**Tutor individual**

> Leé TUTOR.md y la Clase 00. Adoptá el modo tutor individual. Sé Python y nunca usé ROS 2. Guiame desde cero, una pregunta por vez. Esperá mis respuestas y adaptá las explicaciones.

**Asistente del profesor**

> Leé TUTOR.md, la guía docente y la Clase 00. Adoptá el modo asistente del profesor. Tengo 120 minutos de clase y 30 de autoevaluación. Ayudame a preparar el dictado, anticipar dificultades y elegir las preguntas principales.

**Laboratorio**

> Leé TUTOR.md, la clase 01, Makefile y docs/entorno.md. En modo laboratorio, analizá mi salida de terminal. Decime qué demuestra y qué prueba harías después para comprobar el montaje.

**Evaluador**

> Leé TUTOR.md, la clase 13 y docs/evaluacion.md. En modo evaluador, contrastá mi tabla y mi gráfica con los criterios, señalá qué evidencia falta y proponeme una meta distinta.

**Revisor pedagógico**

> Leé TUTOR.md y la clase 00 con sus figuras. En modo revisor pedagógico, seguí las etapas 10 y 11 con los desplegables cerrados. Identificá supuestos y proponé una comprobación sin editar archivos.

Para retomar otro día, pedí el resumen de cierre y guardalo localmente. En la nueva conversación volvé a compartir TUTOR.md, la clase y el resumen. Indicá «Retomá desde el próximo punto de partida». El asistente podría no conservar la sesión anterior.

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

[Preparación y diagnóstico](docs/entorno.md) · [Comandos](docs/ayuda.txt) · [Guía docente](docs/docente.md) · [Evaluación](docs/evaluacion.md)
