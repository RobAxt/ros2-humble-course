# Evaluación y evidencias

[Índice](CURSO.md) · [Guía docente](docente.md) · [Prueba piloto](#piloto) · [Rúbrica de 100 puntos](#rubrica)

## Seguimiento formativo

Durante cada práctica, compará predicción y observación. Registrá en la [bitácora](../curso/plantillas/bitacora.md) qué hizo sin ayuda, qué pista necesitó y cómo respondió ante un caso distinto. No conviertas estos estados en puntos. La devolución de la IA es orientativa. La calificación definitiva corresponde al docente.

| Capacidad | Qué pedir | Si falta evidencia |
|---|---|---|
| Comprensión y razonamiento | En 00–02 separar orden, supuesto y medición | Probar una rueda suspendida o una pose ausente |
| Programación | En 03–07 mostrar un cambio y observarlo desde otro proceso | Repetir con un valor nuevo y rastrear el callback |
| Mediciones y diagnóstico | En 05, 08 y 09 contrastar tiempos y perfiles | Repetir cambiando una sola condición |
| Diseño experimental | En 10–13 fijar marco, origen y condiciones comparables | Identificar la variable que se mezcló |
| Decisiones y transferencia | En 14 predecir el giro a otra meta y justificar límites | Comparar cálculo previo y CSV |
| Documentación | En todas registrar contexto, versiones, unidades y resultado | Pedir a otra persona reproducir el ensayo |

**Ejemplo de devolución.** «Mostraste el intento de publicación en el CSV. Falta saber qué recibió el otro extremo. Repetí el corte con el observador del banco y señalá el último Twist». Conservá evaluaciones individuales en privado.

### Evidencia y devolución de la clase 00

Evaluá cada criterio como autónomo, con pista o pendiente. Pedí que repita sin ayuda una variante del que necesitó pista.

| Evidencia | Para considerarla lograda |
|---|---|
| Hipótesis y cuenta | Distingue pedido, valor observado y supuesto, con unidades. |
| Diagnóstico | Da un contraejemplo físico y conserva como desconocido el intervalo sin lectura. |
| Algoritmo | Usa referencia inicial, cruce de umbral y plazo. Distingue orden de parada y evidencia de reposo. |
| Dibujo y defensa | Cierra el lazo con signo correcto, identifica emisor y receptor y explica una limitación. |

En los 30 min autónomos pedí la autoevaluación y la [bitácora](../curso/plantillas/bitacora.md). La transferencia opcional lleva 60 min. La solución desplegable al final de 00 permite corregir la entrega. Verificá 20.372 cuentas, 8 % de discrepancia y sobrepaso desde 12 hasta menos de 16 cm. Aceptá otro algoritmo si justifica supuestos, tolerancia y verificación. Estas actividades opcionales no condicionan el paso a 01 ni cambian la rúbrica final.

**Piloto.** Usá la ficha de esta guía. Primero ensayá solo la ruta esencial. Medí cada bloque y anotá si el alumno anticipa el deslizamiento, cuestiona el instante inicial y propone un timeout antes de desplegar las respuestas. Registrá el primer concepto que necesitó ayuda. Al cierre, cambiá el piso y pedí otra explicación sin consultar la guía. Hacé la ampliación en otra sesión. Los tiempos son estimaciones pendientes de validación.

## Corrección durante la práctica

Usá la pista de la ficha correspondiente antes de mostrar la solución. Para dar por lograda cada práctica pedí también la evidencia del cierre de su guía. La [tabla de conducción](docente.md#mapadocente) permite elegir el encuentro. En cada ficha, «Dificultades frecuentes» indica cómo intervenir y «Cuándo avanzar» qué volver a comprobar.

<a id="piloto"></a>

## Ficha para una prueba piloto

La tutoría de 00 aportó observaciones cualitativas. Queda pendiente medir los tiempos de la versión revisada con un pasante. Probá primero 00–03, después 04 en un clon nuevo y finalmente 13–14. Dejá que intente cada paso antes de ofrecer la pista. Usá una ficha por clase y compará los tiempos con el [índice](CURSO.md) antes de ajustar la carga.

| Registro | Estimado (min) | Real (min) |
|---|---|---|
| Clase y fecha | | |
| Instalación y descargas | | |
| Compilación | | |
| Aprendizaje guiado | 120 | |
| Trabajo autónomo | | |

- Primer bloqueo y minuto en que apareció …
- Comando o concepto confuso …
- Ayuda necesaria y resultado al repetir sin ayuda …
- Evidencia obtenida y ubicación local …
- Explicación final del alumno en sus palabras y qué cambiaría al repetir …

<a id="rubrica"></a>

## Evaluación sumativa

Para la defensa final reuní el código, las mediciones y los ensayos de [13](clases/13.md) y [14](clases/14.md) con el [contrato del banco](../curso/05_integrador/README.md). Registrá el archivo o la observación que respalda cada mitad de fila. Por ejemplo, si solo se demuestra A en una fila de 20, corresponden 10 puntos.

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
| 10 | Explicación del callback y del reloj | Defensa de tolerancia y ganancia |
| 10 | Nueva meta ensayada | Predicción contrastada con la medición |

Para la transferencia proponé (6,8) como primera meta. Pedí un ensayo desde reset, un cálculo previo del rumbo y una explicación de por qué el programa no evita obstáculos. Pedí que explique una modificación en vivo antes de acreditar autoría. Una ejecución copiada solo acredita las mediciones que pueda demostrar. Las extensiones opcionales y el hardware adicional no suman ni restan.
