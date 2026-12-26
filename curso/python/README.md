# Python desde cero para ROS 2

En la PC ejecutá `make aula`. En el aula, copiá los ejemplos una sola vez a una carpeta de trabajo. El original queda disponible en `~/curso/python` para comparar.

    mkdir -p ~/ros2_ws/practicas
    cp -in ~/curso/python/*.py ~/ros2_ws/practicas/
    cd ~/ros2_ws/practicas
    python3 01_velocidad.py

Abrí el archivo con `vim 01_velocidad.py` o desde el editor de la PC en `ros2_ws/practicas`. En cada práctica predecí la salida, ejecutá el programa, cambiá un solo valor y explicá qué cambió. La primera línea entre comillas triples propone un desafío.

| Archivo | Qué aprender | Cómo comprobarlo |
|---|---|---|
| 01_velocidad.py | El signo = guarda un valor. print lo muestra. | 25 vueltas en 2 segundos dan 750 RPM. |
| 02_limites.py | if elige un bloque según una condición. Usá cuatro espacios para sangrar. | 1500 todavía está dentro del límite. Probá >=. |
| 03_integracion.py | for repite el bloque. range(63) recorre 0 a 62. | Desde 6.552444 a 2 unidades/s, verificá 8.568444. |
| 04_cinematica.py | def agrupa instrucciones. return devuelve resultados. | Con rumbo pi, desde (5,5) terminás cerca de (3,5). |
| 05_muestras.py | Una lista ordena muestras. Las claves del diccionario identifican cada campo. | Una cuarta medición de 1100 baja la media a 1400. |
| 06_motor.py | Una clase describe objetos. Cada instancia guarda sus propias RPM. | Cambiar el segundo motor debe dejar el primero en 1200. |
| 07_control.py | import permite usar el regulador de otro archivo. | Con 1200 medidos y referencia 2000, la corrección queda limitada a 100. |
| 08_fallas.py | try y except permiten continuar tras una conversión inválida. | Deben verse tres resultados, incluido el cero válido. |
| 09_temporizador.py | monotonic mide intervalos. sleep cede tiempo al sistema. | Anotá la diferencia entre cada instante real y el previsto. |
| 10_telemetria.py | El temporizador llama a la función medir. spin procesa eventos. | Desde otra aula ejecutá `ros2 topic hz /curso/rpm`. A 0,2 segundos esperá unos 5 Hz. |

## Integrador de TurtleSim

1. En la PC abrí `make sim` y en otra terminal `make monitor`. Cerrá el teclado y otros publicadores de velocidad.
2. En una tercera terminal abrí `make aula`. Ejecutá `ros2 run rqt_plot rqt_plot /curso/error/data` para graficar la distancia al objetivo. Si la curva está vacía, agregá el tópico cuando empiece la trayectoria.
3. En la PC ejecutá `make integrador`. El programa recorre cuatro puntos. Para ver las conexiones ejecutá `make grafico` en otra terminal.
4. Revisá el CSV nuevo en `ros2_ws/trayectoria_*.csv`. Cada fila contiene segundos, número de punto, posición, referencia, distancia y velocidades comandadas. La distancia puede saltar al cambiar de objetivo. Comprobá que el último error de cada tramo sea menor o igual a 0,08.
5. Copiá `~/curso/integrador/control.py` a tu carpeta de prácticas. Ejecutá la copia con `python3 control.py`. Primero dejá un único punto en PUNTOS. Después modificá la ganancia de velocidad y compará los tiempos del CSV. Por último, cerrá TurtleSim durante una prueba y observá el controlador y el monitor.

El controlador calcula la distancia con hypot y el ángulo hacia el objetivo con atan2. Primero alinea el rumbo y después avanza con velocidad proporcional a la distancia. Aborta ante pérdida de posiciones válidas durante medio segundo o al superar un minuto. El temporizador mide recepción local. Pose carece de marca de adquisición. Usá este ejemplo exclusivamente en el simulador.
