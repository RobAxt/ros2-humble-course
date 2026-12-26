# Integrador de TurtleSim

1. En la PC abrí `make sim` y en otra terminal `make monitor`. Cerrá el teclado y otros publicadores de velocidad.
2. En una tercera terminal abrí `make aula`. Ejecutá `ros2 run rqt_plot rqt_plot /curso/error/data` para graficar la distancia al objetivo. Si la curva está vacía, agregá el tópico cuando empiece la trayectoria.
3. En la PC ejecutá `make integrador`. El programa recorre cuatro puntos. Para ver las conexiones ejecutá `make grafico` en otra terminal.
4. Revisá el CSV nuevo en `ros2_ws/trayectoria_*.csv`. Cada fila contiene segundos, número de punto, posición, referencia, distancia y velocidades comandadas. La distancia puede saltar al cambiar de objetivo. Comprobá que el último error de cada tramo sea menor o igual a 0,08.
5. Copiá `~/curso/05_integrador/control.py` a tu carpeta de prácticas en ~/ros2_ws/src/fundamentos_python. Ejecutá la copia con `python3 control.py`. Primero dejá un único punto en PUNTOS. Después modificá la ganancia de velocidad y compará los tiempos del CSV. Por último, cerrá TurtleSim durante una prueba y observá el controlador y el monitor.

El controlador calcula la distancia con hypot y el ángulo hacia el objetivo con atan2. Primero alinea el rumbo y después avanza con velocidad proporcional a la distancia. Aborta ante pérdida de posiciones válidas durante medio segundo o al superar un minuto. El temporizador mide recepción local. Pose carece de marca de adquisición. Usá este ejemplo exclusivamente en el simulador.
