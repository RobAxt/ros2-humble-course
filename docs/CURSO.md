# ROS 2 Humble · Índice de clases

## 📖 Autodidacta

Empezá por [00](clases/00.md) con papel o un editor. Probá tu hipótesis antes de consultar las [soluciones](soluciones.md) y contrastá tus evidencias con la [autoevaluación](evaluacion.md).

## 🤖 Con asistente de IA

Pedile al asistente que lea [TUTOR.md](../TUTOR.md) y [00](clases/00.md) y empiece por una sola pregunta. Si no accede a los archivos, adjuntalos o pegá la sección correspondiente. [Mensajes para empezar y retomar](../README.md).

## Organización

Podés pasar de un recorrido al otro desde la última etapa registrada. Desde 01 usás el entorno de prácticas y desde 03 necesitás Python básico.

Son 15 clases de dos horas (30 horas en total). Estimá otras 18 horas de trabajo autónomo, incluidas lectura de guías, programación, análisis y registro de evidencias. Calculá 30 min por clase de 00 a 02, 1 h por clase de 03 a 12, 2 h para 13 y 4 h 30 para 14. Medí aparte la instalación y las compilaciones, que dependen del equipo y la conexión. La nivelación y los laboratorios quedan fuera de esas horas. Guardá en una copia de la [bitácora](../curso/plantillas/bitacora.md) tu predicción, lo que probaste y lo que observaste.

[🟢 Nivelación](nivelacion.md) · [🟣 Laboratorio opcional](laboratorio.md) · [Inicio](../README.md)

## 🔵 Secuencia principal

### Primeros pasos

- [00 · ¿Cómo sabemos que un robot se movió?](clases/00.md) — Defender un desplazamiento de 3 m desde la medición hasta el grafo de ROS 2. Cuatro bloques esenciales de 25, 25, 35 y 35 min más 30 min autónomos. Fuera de la carga principal podés sumar 2 h de ampliación de base y 1 h de transferencia. Elegí también rutas opcionales de matemática (90 min), control (75), instrumentación (75), comunicaciones (60) y software (45), con ejercicios incluidos.
- [01 · Un entorno reproducible](clases/01.md) — Comparar dos intérpretes de Python, verificar el entorno de ROS 2 y seguir un archivo entre la PC y el contenedor.
- [02 · Leer el grafo](clases/02.md) — Comparar grafos y medir órdenes y estado.

### Programar y conectar nodos

- [03 · Tu primer nodo](clases/03.md) — Publicar una orden y reconocer callbacks.
- [04 · Del script al paquete](clases/04.md) — Instalar un script conocido y diagnosticar el entorno.
- [05 · Tiempo y estado](clases/05.md) — Medir dos tasas y detectar muestras viejas.
- [06 · Elegir una interfaz](clases/06.md) — Ejecutar un servicio y una acción y transportar un tipo propio.
- [07 · Dos sensores](clases/07.md) — Resolver nombres efectivos y distinguir configuración inicial y dinámica.

### Medir y diagnosticar la comunicación

- [08 · Descubrimiento y calidad de servicio](clases/08.md) — Construir la matriz de fiabilidad y probar un lector tardío.
- [09 · Registrar y reproducir](clases/09.md) — Grabar cuatro canales y contrastar conteos y tiempos.

### Ubicar y representar el robot

- [10 · Marcos y tiempo](clases/10.md) — Calcular una inversa y verificarla con TF2.
- [11 · Del dibujo al modelo](clases/11.md) — Generar una descripción y comprobar su transformación.
- [12 · Ver y simular](clases/12.md) — Visualizar marcos en RViz2 e identificar la simulación física.

### Controlar y verificar la llegada

- [13 · Control de posición sobre X](clases/13.md) — Integrar una orden y comparar dos controles desde la misma pose.
- [14 · Llegar y detectar fallos](clases/14.md) — Implementar una ley de control y defender una parada con evidencia.

