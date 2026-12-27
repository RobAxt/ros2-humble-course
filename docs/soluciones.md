# Soluciones razonadas y variantes

[Guía de conducción](docente.md) · [Criterios](evaluacion.md) · [Referencia de laboratorio](#refcurso)

[00](#sol00) · [01](#sol01) · [02](#sol02) · [03](#sol03) · [04](#sol04) · [05](#sol05) · [06](#sol06) · [07](#sol07) · [08](#sol08) · [09](#sol09) · [10](#sol10) · [11](#sol11) · [12](#sol12) · [13](#sol13) · [14](#sol14)

Elegí la actividad después de escuchar la explicación del grupo. Una alternativa vale si respeta el contrato y aporta evidencia comparable. Las soluciones de autoestudio siguen en las clases.

<a id="sol00"></a>

## 00 · Del programa a la evidencia

[Práctica](clases/00.md) · [Conducción](docente.md#aula00) · [Talleres](clases/00.md#ejercicios00) · [Transferencia de 5 m](clases/00.md#cinco00)

**Comprobación de salida.** Si la pared se aleja en el sentido del avance, Δalcance = Δpared − Δrobot. Con −3 m y +0,5 m, el robot avanzó 3,5 m. Aceptá un dibujo a escala con la misma convención. Si se desconoce el movimiento de la pared, la lectura aislada no basta para decidir.

### A · Movimiento y medición · 25 min

Buscá que separe intención, acción y evidencia. Dedicá 5 min al programa, 12 a la rueda y 8 a suspender el chasis. Si iguala orden y velocidad, preguntá «¿Qué dato del programa proviene del piso?». Primera pista, hacé una marca en el borde. Segunda, desenrollá una vuelta y dividila por la cantidad de cuentas.

Esperá d = vt solo bajo velocidad real constante. Con 0,10π m por vuelta, 3.000 / (0,10π) ≈ 9.549,30 cuentas. Verificá por qué el primer entero suficiente es 9.550. El giro correcto puede coexistir con avance cero. Si culpa al encoder, pedí identificar qué magnitud dejó de representar el giro. En los 10 min extra, contrastá ciclos por eje, cuadratura y reducción.

### B · Sensores y estimación · 25 min

Dedicá 7 min a identificar magnitudes, 8 a comparar dos historias y 10 a la pared. Buscá que el alumno delimite lo que puede inferir. Ante «aceleración cero implica reposo», preguntá «¿Qué pasaría en un tren que mantiene su velocidad?». Primero pedí dos velocidades constantes distintas. Después fijá las mismas lecturas periféricas con el chasis retenido y sin retener. Aceptá que pida condiciones iniciales e historial. Rechazá una conclusión formal sobre observabilidad basada solo en un instante.

Esperá 5 − 2,6 = 2,4 m, 2,4 / 3 = 0,8 m/s y 0,6 / 3 = 20 % bajo los supuestos de la guía. Si llama absoluta a la posición, pedí que gire el haz. Si cuestiona el cero inicial, conservá la duda hasta el siguiente bloque. En los 40 min extra, integrá un sesgo constante con v = bt y x = bt²/2. Para 10 y 60 s obtenés 0,5 y 18 m ficticios. Pedí explicar por qué dos sensores pueden compartir una ambigüedad aun con un filtro.

### C · Muestreo y realimentación · 35 min

Reservá 10 min al pulso, 8 a seguir una medición y 17 al bucle. Si infiere reposo de cuatro ceros, preguntá «¿Qué parte del segundo no observaste?». Primero marcá los instantes. Después superponé el pulso y desplazá la rejilla. A 1 Hz en la fase indicada se pierde el arranque. Contrastá ese caso con la IMU a 100 Hz y la consulta de la última muestra a 1 Hz. Pedí que ubiquen dónde se pierde el pulso en cada viaje y qué cambiaría con un buffer. Dejá pendiente cómo medir la recepción.

Para revisar el algoritmo usá un salto de 2,99 a 3,01 m y una serie constante. Valorá que surja el plazo sin ayuda. Si el alumno usa igualdad, preguntá qué números llegó a observar. Si confía en el timeout, pedí señalar dónde se consulta el reloj al bloquearse la lectura. En los 40 min extra, calculá 0,8 / 0,2 = 4 m/s² y el área 0,08 + 0,8 × 2,8 = 2,32 m. Distinguir este resultado del caso instantáneo es parte del diagnóstico. Contrastá fases, aliasing y secuencias duplicadas.

### D · Control y arquitectura · 35 min

Usá 6 min para el lazo, 9 para la parada, 5 para la ley proporcional y 15 para el grafo, la traza y la defensa. Ante un frenado instantáneo, preguntá «¿Cuándo se entera el controlador y cuándo está quieto el chasis?». Primera pista, dibujá los instantes en ese orden. Segunda, calculá el área del triángulo de frenado y sumá el rectángulo de espera. En la etapa 14 el cálculo de frenado es un desarrollo docente. Una vez presentada la pose de TurtleSim, retomá la pregunta de la etapa 11. A 62,506 Hz hay unos 16 ms entre recepciones. Pedí que expliquen por qué ese intervalo no mide latencia ni revela el ritmo interno del simulador.

Esperá e = referencia − medición, a = −2,5 m/s² y 0,20 m de frenado y una distancia por espera inferior a 0,10 m. En la ley unilateral, con error de −0,12 m hay orden cero fuera de tolerancia. Pedí seguir el camino de Twist y el de Pose en sentidos opuestos. Si adjudica al supervisor autoridad de parada, preguntá por qué canal llega su decisión al actuador. En los 30 min extra, variá por separado latencia y ganancia. La traza da +1 u, 0 u y desconocido. Al recuperar x = 5 u el último intervalo da 0 u.

<a id="rutasdoc"></a>

<details>
<summary>Intervenciones para las cinco rutas opcionales de 00</summary>

### Intervenciones para las rutas opcionales

Las siguientes filas son para consulta. En cada una, planteá la primera pregunta sin leer las demás columnas. La columna central indica qué razonamiento buscar y qué cálculo pedir. Los desarrollos completos y las respuestas del taller están en la [clase 00](clases/00.md).

**Matemática · 90 min con los dos ejercicios**

| Pregunta disparadora | Respuesta esperable | Error frecuente | Seguimiento | Evidencia |
|---|---|---|---|---|
| ¿Se acaba el error continuo? | Con referencia fija, de/dt = −Kp e. Desde 1 m y 1 s⁻¹, el error alcanza 0,02 m a ln(50) s. | Confundir límite cero con llegada exacta finita | ¿Qué valor tiene la exponencial a 10 s? | Distingue cruce de tolerancia y límite. |
| ¿Hace falta integral? | P ya converge en este modelo. I acumula y D responde a la tendencia. | Agregar acciones sin hipótesis | ¿Qué ocurre si sigue acumulando en saturación? | Explica windup y ruido en D. |
| ¿Qué mantenés entre muestras? | vₖ fija durante T, avance vₖT. | Actualizar la orden a mitad del paso | ¿Cuál es x₁ con 1 m/s por 0,1 s desde 2 m? | Obtiene 2,1 m y continúa seis filas. |
| ¿De dónde viene el 1? | Es el coeficiente de eₖ en eₖ − KpTeₖ. | Perder el menos al sustituir | ¿Podés marcar la resta x_ref − xₖ antes de factorizar? | Reconstruye 3,5 m y −0,5 m por ambos caminos. |
| ¿Qué se conserva al oscilar? | a negativo alterna el signo. Solo a = −1 conserva la amplitud alternando. | Equiparar alternancia y persistencia | ¿Cuánto vale e₂ con a = −0,5? | Da 0,25 m desde 1 m y deduce 20 s⁻¹ para T = 0,1 s. |
| ¿Dónde está el polo? | La repetición produce aⁿe₀. Dentro del círculo unitario decae. | Creer que todo polo negativo es estable | ¿Qué pasa con −2 y con +1? | Clasifica los siete casos y usa escalas separadas. |
| ¿Por qué 2f? | Restar 1 a la desigualdad doble y multiplicar por −1 invierte los signos. | Incluir la igualdad en la convergencia | ¿Cómo queda el factor en el límite? | Obtiene 0 < KpT < 2 y explica sus hipótesis. |
| ¿Qué criterio usa la frecuencia de una señal? | Muestreo de banda limitada y estabilidad del error resuelven preguntas distintas. | Identificar la ganancia con una frecuencia máxima | ¿Qué analiza el criterio de Nyquist de lazo abierto? | Justifica f > 7,5 Hz sin recurrir a Shannon. |

**Control · 75 min con los dos ejercicios**

| Pregunta disparadora | Respuesta esperable | Error frecuente | Seguimiento | Evidencia |
|---|---|---|---|---|
| ¿Dónde empezás a frenar? | Área triangular v²/(2b) más vτ para demora τ y magnitud de desaceleración b. | Mantener 400 ms y b fijos al variar v | ¿Qué tiempo de frenado queda a 0,5 m/s? | Calcula 0,2 s, 5 cm y explica la llegada corta al anticipar. |
| ¿Alcanza la tasa media? | Para 160 ms y 15 s⁻¹, a = −1,4. | Deducir divergencia de un atraso | ¿Cuánto vale el producto de los cinco factores? | Obtiene −0,0875 y distingue cota suficiente de necesidad. |
| ¿Quién actúa sin mensajes? | El callback de datos deja de correr. El temporizador puede verificar edad. | Suponer frescura por periodicidad | ¿Dónde se revisa el deadline? | Dibuja A, B y C ante el mismo silencio. |
| ¿Quién manda al motor? | El árbitro selecciona una propuesta. El watchdog vigila vigencia. | Confiar en un diagnóstico para detener | ¿Qué pasa si cae el árbitro? | Señala la salida única y separa protección local de supervisión. |

**Instrumentación · 75 min con los tres ejercicios**

| Pregunta disparadora | Respuesta esperable | Error frecuente | Seguimiento | Evidencia |
|---|---|---|---|---|
| ¿Cuándo se midió? | Edad = uso − adquisición en reloj compatible. | Tomar cualquier stamp como adquisición | ¿Qué significa un nuevo sello sobre el mismo dato? | Distingue disponibilidad, frescura, validez y coherencia en cinco casos. |
| ¿Qué falla a los 300 ms? | Se detecta desacuerdo, quedan varias causas. | Aislar sin evidencia | ¿Qué tercera referencia pedirías? | Propone prueba discriminante y criterio de recuperación. |
| ¿Está invertido el delta? | Ambas diferencias son actual menos inicial. Con pared fija, Δx = −Δd. | Negar dos veces o mezclar marcos | ¿Dónde está el eje positivo? | Calcula 0,50 − 0,20 = 0,30 m. |
| ¿Qué pasa al recuperar adherencia? | A 600 ms r del paso es cero y el acumulado 0,30 m. | Borrar el historial | ¿Están alineados los tiempos? | Completa dos intervalos nuevos y explica qué conserva cada residuo. |
| ¿Qué aporta una excitación? | En simulación, un transitorio puede distinguir hipótesis compatibles en régimen. | Considerar un pico prueba inequívoca | ¿Cómo cambia la lectura al recuperar adherencia? | Formula dos predicciones y una explicación alternativa. |
| ¿Qué significa integrar durante 0,5 s? | Δv = −1 m/s, vf = v₀ − 1 m/s. | Suponer reposo final | ¿Qué inicial produce inversión? | Calcula las tres velocidades finales y el desplazamiento desde 1 m/s. |

**Software · 45 min y comunicaciones · 60 min, con sus ejercicios**

| Pregunta disparadora | Respuesta esperable | Error frecuente | Seguimiento | Evidencia |
|---|---|---|---|---|
| ¿Qué bloquea la pantalla? | En un hilo todo espera. 100 ms abarcan 20 períodos de IMU. | Afirmar 20 pérdidas seguras | ¿Hay cola en el dispositivo? | Compara dos diseños y separa espera de pérdida. |
| ¿Qué aísla un hilo? | Comparte memoria. Otro proceso aporta separación adicional. | Suponer tiempo real por usar ROS | ¿Qué pasa si se rompe el registro? | Traza qué tareas siguen y quién detecta el fallo. |
| ¿Qué valida el broker? | Un JSON válido admite cadena o número. | Operar sobre supuestos códigos ASCII | ¿Por qué una multiplicación no falla? | Predice 50.8, repetición y TypeError. |
| ¿Basta el tipo? | El contrato incluye unidad, rango, sello y significado. | Confiar en un float sin unidad | ¿Cómo interpretarías 77 °F? | Convierte a 25 °C y propone una interfaz estándar. |
| ¿Quién distribuye los mensajes? | MQTT usa broker. En SIMPLE los extremos DDS se emparejan. | Traducir QoS nivel por nivel | ¿Qué conservaría un puente a SCADA? | Dibuja dos recorridos del mismo dato y define registro. |
| ¿A quién se anuncia un participante? | En la configuración habitual se usa multicast de grupo en SPDP. SEDP presenta extremos. | Confundir broadcast, descubrimiento y entrega | ¿Qué cambia con pares conocidos o servidor? | Separa anuncios, compatibilidad y datos en un diagrama. |
| ¿Quién recibe /cmd_vel? | Ambos receptores compatibles podrían recibir. | Creer que el prefijo cambia nombres absolutos o protege acceso | ¿Qué cambiaría al quitar la barra inicial? | Resuelve los nombres y distingue dominio, remapeo y segmentación. |

En el próximo piloto, cronometrá la ruta esencial sin estos talleres. En otra sesión elegí una dificultad por vez, pedí una nueva predicción con datos distintos y anotá si la explicación se sostiene sin ayuda. Las duraciones opcionales son estimaciones, no mediciones de la tutoría.

</details>

<a id="sol01"></a>

## 01 · Un entorno reproducible

[Actividad y consignas](clases/01.md) · [Conducción y diagnóstico](docente.md#aula01)

**Práctica y programación**

En el aula se espera humble, 25, 1. Aceptá `import os` seguido de `print(os.getenv('ROS_DISTRO') or 'sin ROS')`. Revisá que identifique el montaje aunque cambie el contenedor.

**Variante y comprobación.** Una copia en practicas permite editar sin tocar /curso, que está montado en solo lectura. También vale verificar el mismo contenido con cat desde ambos lados. Reiniciar por sí solo no demuestra qué se montó.

**Error frecuente.** Busca el archivo en /tmp. Seguí el montaje desde la PC.

**Aceptación.** Compará el mismo nombre tras reiniciar y pedí identificar el renderizador.

<a id="sol02"></a>

## 02 · Leer el grafo

[Actividad y consignas](clases/02.md) · [Conducción y diagnóstico](docente.md#aula02)

**Práctica y programación**

Usá `math.degrees(pose.theta)` con import math. El giro puro cambia theta y el avance cambia x o y. Exigí separar frecuencia de recepción y velocidad.

**Variante y comprobación.** Para un giro de π/2 rad esperá 90°. También vale multiplicar por 180/π. Con rumbo π/2 el avance se verá sobre todo en y. Contrastá la pose, incluso si Color permanece fijo.

**Error frecuente.** Dibuja echo como emisor de Pose. Mirá qué contador cambia.

**Aceptación.** Al cerrarlo baja el número de lectores. El simulador sigue publicando.

<a id="sol03"></a>

## 03 · Tu primer nodo

[Actividad y consignas](clases/03.md) · [Conducción y diagnóstico](docente.md#aula03)

**Práctica y programación**

01 solo construye. 02 publica. En `__init__` agregá `self.n = 0`, en recibir `self.n += 1` y en lugar del filtro de cambios `if self.n % 10: return`. Un echo también cuenta como suscriptor.

**Variante y comprobación.** También vale un contador modular que vuelva a cero. Incrementalo antes de filtrar. La variante de quinta pose usa divisor 5. Un lector externo verifica el envío, aunque el simulador esté cerrado.

**Error frecuente.** Presenta el print como recepción. ¿Qué observa otro proceso?

**Aceptación.** Exigí que echo indique el nuevo valor y revisá el contador con color constante.

<a id="sol04"></a>

## 04 · Del script al paquete

[Actividad y consignas](clases/04.md) · [Conducción y diagnóstico](docente.md#aula04)

**Práctica y programación**

Otra entrada válida es `'reloj = pulso_aula.pulso:main',`. Deben aparecer ambos. El enlace facilita editar Python, pero el registro requiere reconstrucción.

**Variante y comprobación.** Cualquier segundo nombre libre asociado al mismo módulo sirve. Aceptá un prefijo previo si identifica su origen. El listado sin restricciones también puede descubrir el ejercicio anidado.

**Error frecuente.** Encuentra latido sin cargar el segundo entorno. Pedí la ruta completa.

**Aceptación.** Contrastá prefix con los dos listados en una terminal limpia.

<a id="sol05"></a>

## 05 · Tiempo y estado

[Actividad y consignas](clases/05.md) · [Conducción y diagnóstico](docente.md#aula05)

**Práctica y programación**

Esperá tasas cercanas a 5 y 10 Hz. Agregá `print(1000*(time.monotonic()-self.ultima))` tras la guarda. Aceptá diferencias explicadas por planificación y carga.

**Variante y comprobación.** También sirve restar dos lecturas monotónicas en nanosegundos y dividir por un millón. La edad desde recepción no mide demora de red. El callback largo puede postergar trabajo listo.

**Error frecuente.** Llama latencia a 100 ms de período. ¿Dónde está el instante de emisión?

**Aceptación.** Revisá dos ventanas de 20 s y que la distancia deje de publicarse sin pose.

<a id="sol06"></a>

## 06 · Elegir una interfaz

[Actividad y consignas](clases/06.md) · [Conducción y diagnóstico](docente.md#aula06)

**Práctica y programación**

Usá `from curso_interfaces.msg import Medida`, callback `def mostrar(m): print(m.distancia)` y `nodo.create_subscription(Medida, '/lectura', mostrar, 10)`. Verificá remaining y resultado SUCCEEDED por separado.

**Variante y comprobación.** Para una consulta breve sirve un servicio, para imágenes un tópico y para calibrar con progreso una acción. Admití protocolos alternativos si identifican metas, respuesta y cancelación. El lector debe mantener spin.

**Error frecuente.** Interpreta aceptación como llegada. Buscá el último estado.

**Aceptación.** Contrastá tres mensajes con echo y pedí justificar servicio para consulta, acción para trabajo cancelable.

<a id="sol07"></a>

## 07 · Dos sensores

[Actividad y consignas](clases/07.md) · [Conducción y diagnóstico](docente.md#aula07)

**Práctica y programación**

La tupla `('este', 'oeste', 'sur')` agrega /sur/sensor. Este y oeste parten de 2.0, solo este cambia a 3.0 y vuelve a 2.0. Un nombre absoluto evita el prefijo de zona.

**Variante y comprobación.** Al empezar, este y oeste dan 2.0. Tras el cambio dan 3.0 y 2.0. Al reiniciar vuelven a 2.0. También vale parametrizar la lista de zonas si cada una conserva su propio nodo y tópico.

**Error frecuente.** Lee el nombre previo al remapeo. Compará el nombre resuelto con la lista.

**Aceptación.** Comprobá recepción en ambas zonas y repetí get tras reiniciar.

<a id="sol08"></a>

## 08 · Descubrimiento y calidad de servicio

[Actividad y consignas](clases/08.md) · [Conducción y diagnóstico](docente.md#aula08)

**Práctica y programación**

| Oferta ↓ / solicitud → | reliable | best_effort |
|---|---|---|
| reliable | compatible | compatible |
| best_effort | incompatible | compatible |

El escritor debe cubrir la garantía solicitada. La compatibilidad no asegura que ya haya una publicación. Con historia de profundidad uno, el lector transient_local puede recibir 1 antes de pulsar Enter. El volatile empieza con 2. Ambos deben recibir 2 en vivo si permanecen conectados. Usá `from rclpy.qos import QoSProfile, ReliabilityPolicy` y `QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)`.

**Variante y comprobación.** También vale cambiar solo la solicitud a best_effort ante oferta best_effort. Justificá el costo de renunciar a reintentos. Al cerrar el escritor se pierde su historia local. Una espera agotada, aislada, no identifica la causa.

**Error frecuente.** Atribuye la historia a reliable. Fijá la fiabilidad y mirá los números.

**Aceptación.** Contrastá tabla, perfiles e identificadores antes y después de Enter.

<a id="sol09"></a>

## 09 · Registrar y reproducir

[Actividad y consignas](clases/09.md) · [Conducción y diagnóstico](docente.md#aula09)

**Práctica y programación**

`print(n/d if d > 0 else 'sin intervalo')`. Contrastá ráfagas de cmd_vel con pose periódica. Un evento grabado carece de la llamada que modificó el parámetro.

**Variante y comprobación.** Tres intervalos en seis segundos dan 0,5 Hz. Aceptá N/duración como densidad sobre una ventana declarada. Para estudiar pausas compará intervalos máximos y dispersión. La reproducción aislada no recalcula la trayectoria.

**Error frecuente.** Calcula tantos intervalos como muestras. Marcá las separaciones en papel.

**Aceptación.** Pedí contrastar tamaño y conteos. A media velocidad se espera aproximadamente la mitad de Hz en una ventana suficiente.

<a id="sol10"></a>

## 10 · Marcos y tiempo

[Actividad y consignas](clases/10.md) · [Conducción y diagnóstico](docente.md#aula10)

**Práctica y programación**

Con `from math import sin, cos`, usá `(-x*cos(a)-y*sin(a), x*sin(a)-y*cos(a), -a)`. La inversa da (0,1) y yaw negativo. Con yaw cero da (−1,0).

**Variante y comprobación.** Otra vía es componer matrices homogéneas y obtener identidad. Exigí unidades y ángulo inverso. Para una imagen usá el instante de adquisición si hay historia temporal suficiente.

**Error frecuente.** Solo niega la traslación. ¿En qué ejes está escrita?

**Aceptación.** Componé directa e inversa sobre un punto y exigí recuperar el original.

<a id="sol11"></a>

## 11 · Del dibujo al modelo

[Actividad y consignas](clases/11.md) · [Conducción y diagnóstico](docente.md#aula11)

**Práctica y programación**

Agregá `<xacro:arg name="yaw" default="0"/>` y `rpy="0 0 $(arg yaw)"`. En el original se espera (0.20,0,0.07) y orientación identidad. Comprobá que distinga origen visual y del joint.

**Variante y comprobación.** Aceptá parametrizar rpy completo si los otros dos ángulos quedan en cero. Comprobá con TF, no solo con la apariencia. El radio visual no desplaza el marco.

**Error frecuente.** Desplaza el visual con TF intacto. Ubicá la unión padre e hijo.

**Aceptación.** Verificá 0,10 m de diferencia horizontal y z constante.

<a id="sol12"></a>

## 12 · Ver y simular

[Actividad y consignas](clases/12.md) · [Conducción y diagnóstico](docente.md#aula12)

**Práctica y programación**

Por ejemplo `rgba="0.8 0.2 0.1 1"`. TF debe permanecer idéntico. Pedí distinguir una escena disponible de una ventana dibujada.

**Variante y comprobación.** Podés leer la odometría con echo aunque la vista en map falle. Admití el análisis sin pantalla si distingue disponibilidad del servidor, renderizado y entrega. Cambiar rgba modifica la apariencia.

**Error frecuente.** Atribuye la física a RViz. Seguí el origen de la odometría.

**Aceptación.** Pedí restaurar base_link o, sin pantalla, distinguir estado de escena de recepción ROS.

<a id="sol13"></a>

## 13 · Control de posición sobre X

[Actividad y consignas](clases/13.md) · [Conducción y diagnóstico](docente.md#aula13)

**Práctica y programación**

Con 1 u/s durante 3,3 s el modelo ideal predice −0,3 u de error. Verificá que las cuatro corridas arranquen en la misma x y que el alumno distinga sobrepaso máximo de error final. Para 2 u los tiempos son 2 y 2,2 s. En cada paso con rumbo cero se integra x sumando v Δt. Si gira, la componente horizontal pasa a ser v cos(theta).

**Variante y comprobación.** En la comprobación v = 2 × (4 − 4,3) = −0,6 u/s. También vale comparar varias repeticiones por estrategia con el mismo reset. El error final no revela por sí solo un cruce anterior.

**Error frecuente.** Compara distintas metas. Revisá la primera fila de cada CSV.

**Aceptación.** Contrastá sobrepaso y error con signo. En la [corrida de referencia](docente.md#aula13), ambos errores finales entran en la banda de ±0,08 u.

<a id="sol14"></a>

## 14 · Llegar y detectar fallos

[Actividad y consignas](clases/14.md) · [Conducción y diagnóstico](docente.md#aula14)

**Práctica y programación**

Contrastá con ley.py de referencia y ensayá el banco. Esperá salida a 0,5 s desde la última válida y monitor sin actualización a 2 s. El monitor vuelve solo. El controlador vencido requiere reinicio.

**Variante y comprobación.** Consultá el [contrato](../curso/05_integrador/README.md) y la [ley de referencia](../curso/05_integrador/ley.py) tras la defensa. Verificá la última muestra de cada punto con distancia ≤ 0,08 u. Sin primera pose válida el plazo es 5 s. Un NaN exige cero y no renueva el plazo. Admití otra normalización angular equivalente si respeta el contrato y el giro corto.

**Error frecuente.** Afirma que el CSV demuestra frenado. ¿Quién escucha Twist?

**Aceptación.** Contrastá la ruta de la ley, la última muestra de cada una de las cuatro metas y el cero del observador.

<a id="refcurso"></a>

## Referencia de laboratorio

En una corrida local sin pantalla el centro medido fue (5,544445, 5,544445). Tras avances se leyó x=8,520445. En otro ensayo nominal de cuatro metas el último error fue 0,07827 u a los 8,777 s. Son ejemplos medidos en condiciones distintas. Para comparar estrategias usá el protocolo de 13.

Para validar escritorio desde una copia limpia, seguí [inicio](../README.md), verificá la ventana y el movimiento por teclado en 02, las aristas en make grafico, el estado en rqt_console de 09, el árbol y la odometría de 12 y la curva en rqt_plot de 14. Para consola repetí el [banco](../curso/05_integrador/README.md).
