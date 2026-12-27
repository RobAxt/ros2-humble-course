# Autoevaluación y devolución formativa

[Índice](CURSO.md) · [Registro individual](#registro) · [Rúbrica de 100 puntos](#rubrica) · [Soluciones opcionales](soluciones.md)

En cada cierre, compará lo que predijiste con lo observado. Clasificá cada capacidad como **sin ayuda**, **con pista** o **pendiente**. Si usaste una pista, repetí la prueba con un dato distinto antes de darla por aprendida. Estos estados no suman puntos. Si estudiás con IA, pedile que identifique en qué evidencia basa su devolución y verificá su razonamiento.

| Capacidad | Qué registrar | Si falta evidencia |
|---|---|---|
| Comprensión y razonamiento | En 00–02 separar orden, supuesto y medición | Probar una rueda suspendida o una pose ausente |
| Programación | En 03–07 mostrar un cambio y observarlo desde otro proceso | Repetir con un valor nuevo y rastrear el callback |
| Mediciones y diagnóstico | En 05, 08 y 09 contrastar tiempos y perfiles | Repetir cambiando una sola condición |
| Diseño experimental | En 10–13 fijar marco, origen y condiciones comparables | Identificar la variable que se mezcló |
| Decisiones y transferencia | En 14 predecir el giro a otra meta y justificar límites | Comparar cálculo previo y CSV |
| Documentación | En todas registrar contexto, versiones, unidades y resultado | Repetir desde tus notas en una terminal nueva |

**Ejemplo de devolución.** «Mostraste el intento de publicación en el CSV. Falta saber qué recibió el otro extremo. Repetí el corte con el observador del banco y señalá el último Twist». Conservá evaluaciones individuales en privado.

### Evidencia y devolución de la clase 00

Después de los 20 minutos de preguntas, usá los 10 de bitácora para comparar tu hipótesis inicial con la explicación actual.

| Evidencia | Para considerarla lograda |
|---|---|
| Hipótesis y cuenta | Distingue pedido, valor observado y supuesto, con unidades. |
| Diagnóstico | Da un contraejemplo físico y conserva como desconocido el intervalo sin lectura. |
| Algoritmo | Usa referencia inicial, cruce de umbral y plazo. Distingue orden de parada y evidencia de reposo. |
| Dibujo y explicación | Cierra el lazo con signo correcto, identifica emisor y receptor y explica una limitación. |

Para la [transferencia opcional de 5 m](clases/00.md#cinco00), reservá 60 minutos aparte. Compará tu cálculo con la solución desplegable. Otra estrategia es válida si explicitás supuestos, tolerancia y verificación. Podés empezar 01 sin completar las ampliaciones.

<a id="registro"></a>

## Registro individual por clase

En una copia de la [bitácora](../curso/plantillas/bitacora.md), compará el tiempo estimado en el [índice](CURSO.md) con el real. Separá instalación, compilación, lectura, experimentos y cierre. Si te falta tiempo, pausá al terminar una prueba y dejá su resultado junto al próximo paso.

- ¿En qué minuto te trabaste y qué concepto o comando faltaba entender?
- ¿Qué pista te ayudó y qué pudiste repetir sin consultarla?
- ¿Dónde quedó la evidencia y qué conclusión te permite sostener?
- ¿Qué cambiarías al repetir? En 00, por ejemplo, cambiá el piso y explicá qué supuesto deja de cumplirse.

<a id="rubrica"></a>

## Balance final

Reuní el código, los registros de [13](clases/13.md) y [14](clases/14.md) y el [contrato del banco](../curso/05_integrador/README.md). Para cada mitad de fila, anotá el archivo, dato o prueba que la respalda. Si solo demostraste A en una fila de 20, contá 10 puntos.

## Rúbrica de 100 puntos

Cada fila suma dos evidencias independientes. Asigná la mitad del máximo por evidencia demostrada, cero por una ausente o fallida. Si falta la parada, registrá el fallo, corregí y repetí antes de considerar operativo el controlador.

| Máximo | Evidencia A | Evidencia B |
|---|---|---|
| 10 | Entorno reproducido desde fuentes | Paquete propio ejecutable |
| 10 | Grafo con tipos y responsables | Justificación de interfaz y QoS |
| 20 | Implementación propia del giro corto y saturaciones | Cuatro llegadas verificadas en CSV |
| 20 | Inicio sin datos y corte con cero observado | NaN, recuperación y plazos diferenciados |
| 10 | Gráfica con unidades y metas | Comparación abierta y cerrada reproducible |
| 10 | Diagnóstico del supervisor | Reproducción autónoma de un fallo |
| 10 | Explicación del callback y del reloj | Justificación de tolerancia y ganancia |
| 10 | Nueva meta ensayada | Predicción contrastada con la medición |

Después del banco original, probá (6,8) como primera meta en una copia. Desde reset calculá primero el rumbo y contrastalo con la medición. Explicá por escrito por qué este programa no evita obstáculos. Para comprobar que dominás tu implementación, cambiá una condición, predecí el efecto y registrá el resultado. Ejecutar la referencia solo acredita las mediciones demostrables. Las extensiones y el hardware opcional no alteran el puntaje.
