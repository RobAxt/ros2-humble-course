# ROS 2 Humble desde cero

Querés que un robot avance tres metros. El programa terminó sin errores. ¿Cómo sabés dónde quedó?

En este curso vas a programar en Python una tortuga simulada, guiarla por cuatro puntos y comprobar con mediciones cuándo llega y cuándo debe frenar. Podés empezar sin experiencia en robótica, sin robot físico y sin instalar nada.

## 📖 Autodidacta

1. **En la [clase 00](docs/clases/00.md)** prepará papel o un editor. Escribí cómo moverías el robot y compará tu predicción con las mediciones antes de abrir las respuestas. Podés completar el curso sin IA, ni acompañamiento externo.
2. **En la [clase 01](docs/clases/01.md)** prepará la computadora y comprobá dónde se guardan tus archivos.
3. **En la [clase 02](docs/clases/02.md)** mové la tortuga con las flechas y observá qué mensajes circulan.
4. **En la [clase 03](docs/clases/03.md)** programá tu primer nodo en Python y enviá una orden de velocidad. En el desafío, usá la posición de la tortuga para decidir cuándo detenerla.

## 🤖 Con asistente de IA

Compartí [TUTOR.md](TUTOR.md) y las clases con tu asistente. Copiá este mensaje para empezar.

> Leé TUTOR.md y la Clase 00. Sé Python y nunca usé ROS 2. Guiame desde cero, una pregunta por vez. Esperá mi respuesta.

Si la IA no puede abrir el repositorio, adjuntá los dos archivos o pegá las instrucciones y la sección que estás estudiando. Sumá la figura o el fragmento de código cuando haga falta. No hay lectura automática ni memoria garantizada entre sesiones.

**Para retomar**, guardá un resumen y compartilo en la conversación nueva junto con TUTOR.md y la clase actual.

> Retomemos la etapa 11 de la Clase 00. Ya ubiqué el pulso de 200 ms. Me falta entender cómo se pierde si la IMU mide a 100 Hz.

**En el laboratorio**, adjuntá también el Makefile, la práctica y la salida relevante sin datos personales.

> En la Clase 01 entré con `make aula` y obtuve `humble 25 1`. ¿Qué comprobé y cómo verifico que mi archivo se conserva?

## El mismo curso en ambos recorridos

Podés cambiar en cualquier etapa. Anotá en la [bitácora](curso/plantillas/bitacora.md) tu última prueba y tu duda, y seguí desde ahí. La clase 00 lleva unos 120 minutos más 30 de cierre, sin instalación. En [01](docs/clases/01.md) preparás la PC y en [02](docs/clases/02.md) empezás a mover la tortuga. Al final vas a programar en Python el seguimiento de cuatro puntos y comprobar qué ocurre si se pierde la posición.

[Índice de las 15 clases](docs/CURSO.md) · [Autoevaluación](docs/evaluacion.md) · [Soluciones opcionales](docs/soluciones.md) · [Manual sin conexión](docs/Curso-ROS2.html) · [Guía rápida de comandos](docs/CHEATSHEET.md) · [PDF A4](docs/CHEATSHEET.pdf)

Conservá juntas las carpetas para acceder a las figuras y ejemplos. La [nivelación](docs/nivelacion.md) y los [laboratorios adicionales](docs/laboratorio.md) son recursos opcionales.

## Cómo obtener el material

**Si ya tenés esta carpeta**, seguí con la clase 00. Si recibiste un ZIP, extraelo completo antes de abrir el manual.

Si usás Git, ejecutá estas órdenes en una terminal de la PC para descargar la versión publicada.

```bash
git clone https://github.com/RobAxt/ros2-humble-course.git
cd ros2-humble-course
```

Para correr los ejemplos de 01 podés copiar las líneas provistas. Para entender la condición y escribir tu propio `mi_entorno.py` al final de 01 necesitás [Python básico](docs/nivelacion.md). Para el laboratorio usás Ubuntu, Make, Docker y Compose. El escritorio requiere además X11 o XWayland, xauth y acceso gráfico. También hay una [modalidad de consola](docs/entorno.md). La primera prueba de diez minutos forma parte de la clase 02 de dos horas.

La carpeta que contiene este README y el archivo `Makefile` se llama **raíz del proyecto**. Desde ahí vas a ejecutar las órdenes que empiezan con `make`.

Si ya preparaste la PC, probá la [primera experiencia de diez minutos](docs/clases/02.md). Para la primera instalación seguí la [clase 01](docs/clases/01.md).

## Dónde encontrar cada cosa

- **Capturas de la Clase 03**. Podés [repetir los experimentos de rqt_graph](scripts/capturas03.md) en una pantalla virtual independiente.

- **docs/clases** contiene las guías en orden. El resto de docs reúne material de consulta.
- **[Mapa de recursos](curso/README.md)**. Buscá tu clase o el archivo que tenés delante para decidir qué ejecutar, qué copiar y qué reservar para después.
- **ros2_ws** es el espacio de trabajo. En `ros2_ws/practicas` encontrás la [práctica fundamental de entorno](ros2_ws/practicas/01/README.md) y los [experimentos opcionales de mensajes y latencia](ros2_ws/practicas/02/README.md). Guardá tus variantes con nombres propios junto a las referencias. Para la Clase 03 usá la carpeta independiente que prepara la clase y dejá los [ejercicios originales](ros2_ws/practicas/03/README.md) para contrastar al final. En `ros2_ws/src` están los paquetes que vas a compilar.

[Preparación y diagnóstico](docs/entorno.md) · [Comandos](docs/ayuda.txt)
