# Guía docente y soluciones

[Índice](CURSO.md) · Pedí una predicción escrita antes de mostrar la referencia. En parejas, alterná quién ejecuta y quién verifica. Para recuperar una clase, repetí la evidencia con una única variable cambiada.

## 00 · ¿Cómo sabemos que un robot se movió?

[Clase del estudiante](clases/00.md) · Prepará papel, una regla y un círculo recortado si querés representar la rueda. La pregunta inicial es cómo garantizar 3 m. Reservá las predicciones escritas para los momentos en que dos explicaciones compiten. Recuperá las propias palabras del alumno y preguntá qué observación lo haría cambiar de opinión.

### Cómo acompañar la lectura

Dejá dos marcas a la vista durante toda la clase. Cada vez que aparezca un instrumento nuevo, volvé a señalar la segunda y preguntá qué puede afirmar ahora el programa sobre esa marca. Dejá tiempo para pensar, incluso si nadie quiere escribir. Si el silencio se alarga, ofrecé una pista que pueda probar con el dibujo. Evitá mostrar de antemano la curva que resuelve la pregunta.

Cuando aparezca una respuesta parcialmente correcta, guardala en la hoja. Por ejemplo, ante «va a oscilar siempre igual», separá las dos predicciones. Primero comprobá si cambia de lado. Después pedí que compare la distancia a la cinta en dos regresos. Dejá que busque una ganancia para la cual su idea original sí funcione. Si la dificultad está en el álgebra, tapá el producto del último término hasta que reconozca la resta que ya conoce.

Aprovechá experiencias de instrumentación. Una pantalla que sigue actualizándose con un sensor congelado permite recuperar el arranque que se perdió entre muestras. Preguntá qué reloj mirarían en cada caso. Para llegar a ROS 2, dejá que propongan su propia organización, incluso con hilos y MQTT, y recorran una lectura desde el instrumento hasta el motor antes de dar nombres a las conexiones.

En la etapa 16, dale tiempo a la solución con Python y MQTT. Si el grupo puede explicar cómo sumaría una pantalla sin tocar el sensor, ya tiene una base para reconocer el mismo patrón en ROS 2. Planteá el cambio de metros a centímetros antes de nombrar la interfaz. Para cerrar, recuperá la prueba de campo. Si un controlador nuevo frena antes al reproducir una grabación, ¿qué hará la siguiente lectura de la pared? La evidencia de comprensión es que el grupo distinga comparar órdenes con las mismas entradas de cambiar una trayectoria simulada. Reservá unos 15 de los 35 minutos del bloque D para este desenlace.

El relato principal llega a la tortuga, la autoevaluación y la bitácora antes del mapa de profundizaciones. Los desplegables sirven para contrastar una hipótesis o rehacer una cuenta. Quien estudia solo debería poder volver al hilo siguiendo las dos marcas. En el piloto, registrá dónde tuvo que retroceder porque faltaba una explicación y dónde volvió por curiosidad. Son dos señales distintas.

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

Usá 6 min para el lazo, 9 para la parada, 5 para la ley proporcional y 15 para el grafo, la traza y la defensa. Ante un frenado instantáneo, preguntá «¿Cuándo se entera el controlador y cuándo está quieto el chasis?». Primera pista, dibujá los instantes en ese orden. Segunda, calculá el área del triángulo de frenado y sumá el rectángulo de espera. El desarrollo de la etapa 14 corresponde a la docente. Una vez presentada la pose de TurtleSim, retomá la pregunta de la etapa 11. A 62,506 Hz hay unos 16 ms entre recepciones. Pedí que expliquen por qué ese intervalo no mide latencia ni revela el ritmo interno del simulador.

Esperá e = referencia − medición, a = −2,5 m/s² y 0,20 m de frenado y una distancia por espera inferior a 0,10 m. En la ley unilateral, con error de −0,12 m hay orden cero fuera de tolerancia. Pedí seguir el camino de Twist y el de Pose en sentidos opuestos. Si adjudica al supervisor autoridad de parada, preguntá por qué canal llega su decisión al actuador. En los 30 min extra, variá por separado latencia y ganancia. La traza da +1 u, 0 u y desconocido. Al recuperar x = 5 u el último intervalo da 0 u.

### Evidencia y devolución

Evaluá cada criterio como autónomo, con pista o pendiente. Pedí que repita sin ayuda una variante del que necesitó pista.

| Evidencia | Para considerarla lograda |
|---|---|
| Hipótesis y cuenta | Distingue pedido, valor observado y supuesto, con unidades. |
| Diagnóstico | Da un contraejemplo físico y conserva como desconocido el intervalo sin lectura. |
| Algoritmo | Usa referencia inicial, cruce de umbral y plazo. Distingue orden de parada y evidencia de reposo. |
| Dibujo y defensa | Cierra el lazo con signo correcto, identifica emisor y receptor y explica una limitación. |

En los 30 min autónomos pedí la autoevaluación y la [bitácora](../curso/plantillas/bitacora.md). La transferencia opcional lleva 60 min. La solución desplegable al final de 00 permite corregir la entrega. Verificá 20.372 cuentas, 8 % de discrepancia y sobrepaso desde 12 hasta menos de 16 cm. Aceptá otro algoritmo si justifica supuestos, tolerancia y verificación. Estas actividades opcionales no condicionan el paso a 01 ni cambian la rúbrica final.

**Piloto.** Usá la ficha de esta guía. Primero ensayá solo la ruta esencial. Medí cada bloque y anotá si el alumno anticipa el deslizamiento, cuestiona el instante inicial y propone un timeout antes de desplegar las respuestas. Registrá el primer concepto que necesitó ayuda. Al cierre, cambiá el piso y pedí otra explicación sin consultar la guía. Hacé la ampliación en otra sesión. Los tiempos son estimaciones pendientes de validación.

### Registro pedagógico de la tutoría de 00

La conversación dejó una pista para enseñar esta clase. El estudiante podía proponer una arquitectura y, al mismo tiempo, necesitar que se detuviera la deducción en un cambio de signo. Alterná el dibujo, una cuenta con unidades y una predicción. Abrí la respuesta solo después de escuchar el argumento. Las observaciones siguientes corresponden a la tutoría. Las actividades de comprobación son propuestas para la próxima sesión.

- **Matemática.** Pidió volver al paso que produce 1 − KpT. Anticipó oscilación sostenida cuando el factor era −0,5 y luego identificó la ganancia de 20 s⁻¹. Calculó correctamente el límite de 7,5 Hz pero lo atribuyó a Nyquist. Pedí separar el origen de cada desigualdad.
- **Instrumentación.** Cuestionó el signo del delta de alcance. Reconoció dos explicaciones para una discrepancia y la dificultad de distinguir reposo de MRU con la IMU. Propuso frenar o invertir para observar el transitorio. Conservá esa idea como simulación, exigiendo escribir primero la velocidad inicial.
- **Control y software.** La preocupación por datos viejos abrió la discusión sobre recepción y adquisición. Propuso hilos y MQTT para desacoplar tareas. Pedí que contraste el caso de un sensor que repite datos con el de un callback que deja de ejecutarse.
- **Comunicaciones.** La hipótesis de broadcast permitió introducir multicast. La propuesta de fijar tipos antes de transmitir permitió distinguir caracteres, tipo numérico y semántica de una temperatura. Pedí un ejemplo de error silencioso además de una excepción.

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

## 01 · Un entorno reproducible

En el aula se espera humble, 25, 1. Aceptá `import os` seguido de `print(os.getenv('ROS_DISTRO') or 'sin ROS')`. Revisá que identifique el montaje aunque cambie el contenedor.

## 02 · Leer el grafo

Usá `math.degrees(pose.theta)` con import math. El giro puro cambia theta y el avance cambia x o y. Exigí separar frecuencia de recepción y velocidad.

## 03 · Tu primer nodo

01 solo construye. 02 publica. En __init__ agregá `self.n = 0`, en recibir `self.n += 1` y en lugar del filtro de cambios `if self.n % 10: return`. Un echo también cuenta como suscriptor.

## 04 · Del script al paquete

Otra entrada válida es `'reloj = pulso_aula.pulso:main',`. Deben aparecer ambos. El enlace facilita editar Python, pero el registro requiere reconstrucción.

## 05 · Tiempo y estado

Esperá tasas cercanas a 5 y 10 Hz. Agregá `print(1000*(time.monotonic()-self.ultima))` tras la guarda. Aceptá diferencias explicadas por planificación y carga.

## 06 · Elegir una interfaz

Usá `from curso_interfaces.msg import Medida`, callback `def mostrar(m): print(m.distancia)` y `nodo.create_subscription(Medida, '/lectura', mostrar, 10)`. Verificá remaining y resultado SUCCEEDED por separado.

## 07 · Dos sensores

La tupla `('este', 'oeste', 'sur')` agrega /sur/sensor. Ambas parten de 2.0, solo este cambia a 3.0 y vuelve a 2.0. Un nombre absoluto evita el prefijo de zona.

## 08 · Descubrimiento y calidad de servicio

| Oferta ↓ / solicitud → | reliable | best_effort |
|---|---|---|
| reliable | compatible | compatible |
| best_effort | incompatible | compatible |

El escritor debe cubrir la garantía solicitada. La compatibilidad no asegura que ya haya una publicación. Con historia de profundidad uno, el lector transient_local puede recibir 1 antes de pulsar Enter. El volatile empieza con 2. Ambos deben recibir 2 en vivo si permanecen conectados. Usá `from rclpy.qos import QoSProfile, ReliabilityPolicy` y `QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)`.

## 09 · Registrar y reproducir

`print(n/d if d > 0 else 'sin intervalo')`. Contrastá ráfagas de cmd_vel con pose periódica. Un evento grabado carece de la llamada que modificó el parámetro.

## 10 · Marcos y tiempo

Con `from math import sin, cos`, usá `(-x*cos(a)-y*sin(a), x*sin(a)-y*cos(a), -a)`. La inversa da (0,1) y yaw negativo. Con yaw cero da (−1,0).

## 11 · Del dibujo al modelo

Agregá `<xacro:arg name="yaw" default="0"/>` y `rpy="0 0 $(arg yaw)"`. En el original se espera (0.20,0,0.07) y orientación identidad. Comprobá que distinga origen visual y del joint.

## 12 · Ver y simular

Por ejemplo `rgba="0.8 0.2 0.1 1"`. TF debe permanecer idéntico. Pedí distinguir una escena disponible de una ventana dibujada.

## 13 · Control de posición sobre X

Con 1 u/s durante 3,3 s el modelo ideal predice −0,3 u de error. Verificá que las cuatro corridas arranquen en la misma x y que el alumno distinga sobrepaso máximo de error final. Para 2 u los tiempos son 2 y 2,2 s. En cada paso con rumbo cero se integra x sumando v Δt. Si gira, la componente horizontal pasa a ser v cos(theta).

## 14 · Llegar y detectar fallos

Contrastá con ley.py de referencia y ensayá el banco. Esperá salida a 0,5 s desde la última válida y monitor sin actualización a 2 s. El monitor vuelve solo. El controlador vencido requiere reinicio.


## Corrección durante la práctica

Usá la pista antes de compartir las respuestas. Para aprobar cada práctica pedí también la evidencia del cierre de su guía.

| Clase | Error observable | Pista para el alumno | Cómo verificar |
|---|---|---|---|
| 00 | Anota −5 u al perder x | ¿Qué valores pudiste leer? | Tapá un extremo y pedí reclasificar ese intervalo. |
| 01 | Busca el archivo en /tmp | Seguí el montaje desde la PC. | Compará el mismo nombre tras reiniciar y pedí identificar el renderizador. |
| 02 | Dibuja echo como emisor de Pose | Mirá qué contador cambia. | Al cerrarlo baja el número de lectores. El simulador sigue publicando. |
| 03 | Presenta el print como recepción | ¿Qué observa otro proceso? | Exigí que echo indique el nuevo valor y revisá el contador con color constante. |
| 04 | Encuentra latido sin cargar el segundo entorno | Pedí la ruta completa. | Contrastá prefix con los dos listados en una terminal limpia. |
| 05 | Llama latencia a 100 ms de período | ¿Dónde está el instante de emisión? | Revisá dos ventanas de 20 s y que la distancia deje de publicarse sin pose. |
| 06 | Interpreta aceptación como llegada | Buscá el último estado. | Contrastá tres mensajes con echo y pedí justificar servicio para consulta, acción para trabajo cancelable. |
| 07 | Lee el nombre previo al remapeo | Compará el nombre resuelto con la lista. | Comprobá recepción en ambas zonas y repetí get tras reiniciar. |
| 08 | Atribuye la historia a reliable | Fijá la fiabilidad y mirá los números. | Contrastá tabla, perfiles e identificadores antes y después de Enter. |
| 09 | Calcula tantos intervalos como muestras | Marcá las separaciones en papel. | Pedí contrastar tamaño y conteos. A media velocidad se espera aproximadamente la mitad de Hz en una ventana suficiente. |
| 10 | Solo niega la traslación | ¿En qué ejes está escrita? | Componé directa e inversa sobre un punto y exigí recuperar el original. |
| 11 | Desplaza el visual con TF intacto | Ubicá la unión padre e hijo. | Verificá 0,10 m de diferencia horizontal y z constante. |
| 12 | Atribuye la física a RViz | Seguí el origen de la odometría. | Pedí restaurar base_link o, sin pantalla, distinguir estado de escena de recepción ROS. |
| 13 | Compara distintas metas | Revisá la primera fila de cada CSV. | Contrastá sobrepaso y error con signo. En una corrida local, 3 s dio +0,008 u frente a +0,078 u con 2/s, compatible con parar dentro de tolerancia. |
| 14 | Afirma que el CSV demuestra frenado | ¿Quién escucha Twist? | Contrastá la ruta de la ley, las cuatro últimas muestras por meta y el cero del observador. |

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

## Referencia de laboratorio

En una corrida local sin pantalla el centro medido fue (5,544445, 5,544445). Tras avances se leyó x=8,520445. En otro ensayo nominal de cuatro metas el último error fue 0,07827 u a los 8,777 s. Son ejemplos medidos en condiciones distintas. Para comparar estrategias usá el protocolo de 13.

Para validar escritorio desde una copia limpia, seguí [inicio](../README.md), verificá la ventana y el movimiento por teclado en 02, las aristas en make grafico, el estado en rqt_console de 09, el árbol y la odometría de 12 y la curva en rqt_plot de 14. Para consola repetí el [banco](../curso/05_integrador/README.md).
