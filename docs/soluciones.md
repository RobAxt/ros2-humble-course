# Soluciones razonadas y variantes

[Índice](CURSO.md) · [Criterios](evaluacion.md) · [Referencia de laboratorio](#refcurso)

[00](#sol00) · [01](#sol01) · [02](#sol02) · [03](#sol03) · [04](#sol04) · [05](#sol05) · [06](#sol06) · [07](#sol07) · [08](#sol08) · [09](#sol09) · [10](#sol10) · [11](#sol11) · [12](#sol12) · [13](#sol13) · [14](#sol14)

Consultá solo la clase que estés resolviendo. Antes de abrir la respuesta, guardá tu predicción. Una alternativa también sirve si respeta el contrato y aporta evidencia comparable.

<a id="sol00"></a>

## 00 · Del programa a la evidencia

[Práctica](clases/00.md) · [Talleres](clases/00.md#ejercicios00) · [Transferencia de 5 m](clases/00.md#cinco00)

Si la pared se aleja medio metro en el sentido del avance y el alcance disminuye tres metros, ¿cuánto avanzó el robot respecto del piso?

<details>
<summary>Contrastar el movimiento de la pared y los cuatro bloques</summary>

Con el eje positivo hacia la pared, Δalcance = Δpared − Δrobot. De −3 m = 0,5 m − Δrobot sale 3,5 m. Si desconocés el movimiento de la pared, la lectura aislada no basta.

- **A.** Tres segundos sirven si la velocidad real es constante e igual a la pedida. Una vuelta mide 0,10π m. Las 9.549,30 cuentas teóricas requieren llegar a 9.550, suponiendo rodadura sin deslizamiento.
- **B.** Con arranque instantáneo, la pared sugiere 2,4 m, media de 0,8 m/s y discrepancia del 20 %. Un sesgo de 0,01 m/s² desde el reposo produce 0,5 m ficticios a los 10 s y 18 m al minuto sin corrección.
- **C.** Con rampa de 200 ms el avance es 0,08 + 0,8 × 2,8 = 2,32 m. Si el algoritmo espera igualdad exacta puede saltar de 2,99 a 3,01 m sin salir. Una llamada bloqueada impide revisar el plazo.
- **D.** En la prueba independiente sobre piso resbaladizo faltan 60 cm. El temporizador corta y el controlador con LiDAR continúa si queda tiempo. En el ensayo de frenado a −2,5 m/s² el frenado desde 1 m/s ocupa 20 cm, y la espera agrega menos de 10 cm. Con error −0,12 m la ley unilateral pide cero fuera de tolerancia. La traza da +1 u, 0 u y desconocido. Al recuperar la última posición de 5 u el cambio final es cero.

En la transferencia de 5 m comprobá 20.372 cuentas, discrepancia del 8 % y sobrepaso desde 12 hasta menos de 16 cm. La clase desarrolla la solución y los límites del modelo.

</details>

<a id="rutas00"></a>

<details>
<summary>Comprobar las cinco rutas opcionales de 00</summary>

### Variantes de práctica

Tapá las demás columnas al intentar cada pregunta. Verificá tu razonamiento con la última columna. Los desarrollos completos y las respuestas del taller están en la [clase 00](clases/00.md).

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

</details>

<a id="sol01"></a>

## 01 · Un entorno reproducible

[Actividad y consignas](clases/01.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

En 🖥️ Host · Administración (A) y 🐳 Aula · Consultas (B), `command -v python3` y `python3 --version` identifican ruta y versión. `python3 -c "import rclpy; print(rclpy.__file__)"` revela el archivo cargado cuando la importación funciona. Puede funcionar en ambas. Si solo funciona en B, ejecutá allí el programa que usa ROS 2.

En 🐳 B, `humble 25 1` identifica la distribución, el dominio y el alcance local de la sesión. Compará `mi_entorno.py` con la [referencia de 01](../ros2_ws/practicas/01/entorno.py) en `~/ros2_ws/practicas/01`.

```python
import os

print(os.getenv("ROS_DISTRO") or "Falta ROS_DISTRO")
```

Con las dos ejecuciones de la clase deberías leer `humble` y luego `Falta ROS_DISTRO`. Omitir esa variable en un proceso no desinstala la biblioteca.

**Variante y comprobación.** Para modificar un ejemplo de `/curso`, montado en solo lectura, haría una copia en `~/ros2_ws/practicas/01`. Allí vi en B la palabra escrita desde `ros2_ws/practicas/01` en la PC. El montaje explica por qué se conservaría al reemplazar el contenedor con la misma carpeta.

**Error frecuente.** Buscar el archivo en `/tmp`. Verificá la carpeta con `pwd` y seguí el montaje desde la PC.

**Aceptación.** Contrastá las rutas y versiones, el contenido compartido, las variables antes y después de reabrir B y las dos ramas del programa. Reiniciar por sí solo no demuestra qué se montó.

</details>

<a id="sol02"></a>

## 02 · Leer el grafo y descubrir quién mueve la tortuga

[Actividad y consignas](clases/02.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

### El lector en grados

En tu copia `ros2_ws/practicas/02/mi_grados.py` conservá el tipo y el tópico. Solo necesitamos importar `math` y convertir el ángulo al preparar el texto. Podés contrastar el resultado con [grados.py](../ros2_ws/practicas/02/grados.py). La referencia deja un espacio antes de °. Esta variante lo imprime junto al número y conserva la limpieza de la plantilla.

```python
"""Cada mensaje de pose dispara una llamada a mostrar."""
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from turtlesim.msg import Pose


def mostrar(pose):
    print(f'x={pose.x:.3f} y={pose.y:.3f} rumbo={math.degrees(pose.theta):.2f}°')


rclpy.init()
nodo = rclpy.create_node('lector_pose')
nodo.create_subscription(Pose, '/turtle1/pose', mostrar, 1)
try:
    print('Mové la tortuga con make mando. Terminá con Ctrl+C.')
    rclpy.spin(nodo)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    nodo.destroy_node()
    rclpy.try_shutdown()
```

**Variante y comprobación.** Para un giro de π/2 rad esperá 90°. También vale multiplicar por 180/π. Con rumbo π/2 el avance se verá sobre todo en y. Contrastá con `ros2 topic echo /turtle1/pose --once` al detenerse. Con 2,016 rad el texto debería mostrar `115.51°`. Cambiar el factor en `print` solo cambia lo que ve quien lee esa terminal.

### Autoevaluación

1. `/turtlesim` publica `turtlesim/msg/Pose` en `/turtle1/pose`. El teclado publica órdenes en otro canal.
2. `hz` estima la tasa de recepción de su suscripción. A 62,5 Hz el intervalo medio es 1 / 62,5 s ≈ 16 ms. No mide la rapidez de la tortuga.
3. `Color` entrega el RGB de la capa de trazos bajo el centro. Puede repetirse si se lee el mismo color en puntos sucesivos. Al limpiar la capa cambia incluso en reposo.
4. Al cerrar un `echo` se pierde una suscripción en ese tópico. Si era el último extremo, el nombre puede desaparecer del grafo. Un publicador que sigue activo no desaparece por cerrar ese lector.
5. El giro puro cambió θ con x e y constantes. Girar cambia la dirección del próximo avance sin desplazar el centro durante el giro.

**Error frecuente.** Dibujar `echo` como emisor de Pose. Mirá qué contador cambia al abrirlo y cerrarlo.

**Aceptación.** Identificás los dos sentidos de comunicación, contrastás la tabla con la orden observada y podés localizar `/lector_pose`. Si la imagen y la terminal parecen contradecirse, identificá los filtros y los lectores activos antes de sacar conclusiones.

</details>

<a id="sol03"></a>

## 03 · Tu primer nodo

[Volver a las consignas](clases/03.md) · Elegí solo el contraste que necesitás.

<details>
<summary>¿Qué demuestra cada terminal?</summary>

`init` prepara el contexto. `Twist()` construye un objeto y `print` lo muestra localmente. En `02_publicar.py` la llamada `salida.publish(mensaje)` ofrece la orden si hay suscripciones detectadas. Sin lectores, el programa agota su espera. E basta para cambiar el resultado aunque no haya simulador. El valor 0,4 en E demuestra recepción allí. Una pose posterior muestra el efecto posible, sin identificar por sí sola la orden exacta.

**Error frecuente.** Confundir el registro de `mostrar` con una llamada. El ejecutor que trabaja durante `spin` toma la muestra y ejecuta la función. Si el callback espera, otro callback de ese ejecutor de un solo hilo debe esperar su turno.

**Aceptación.** Conservá el Twist de E, los cambios de x y rumbo y una explicación del silencio de color. Para acreditar una parada contrastá la orden explícita de cero con varias poses posteriores, x estable y velocidades nulas.

</details>

<details>
<summary>¿Cómo cuento sin perder el anuncio de cambio?</summary>

**Variante y comprobación.** Con módulo conservás el total de callbacks. Si preferís contar hasta diez y reiniciar el contador, ponelo en cero tras la impresión periódica. Para pose usá cinco. Ningún contador da por sí solo la secuencia del emisor.

Con diez poses idénticas se imprimen la quinta y la décima. Con diez colores iguales se anuncia el primero y se imprime la décima muestra. Si cambia justo en la décima, deben salir el aviso de cambio y la lectura periódica. Un `elif` o un retorno temprano podría silenciar uno de ellos. El filtro RBE sigue funcionando.

[Ver lector de pose](../curso/01_turtlesim/referencias03/03_pose_OOP.py)

<!-- ejemplo03:03_pose_OOP.py -->

[Ver lector de color](../curso/01_turtlesim/referencias03/04_color.py)

<!-- ejemplo03:04_color.py -->

En 🐳 Programas (C) podés probar las referencias sin modificar tus archivos. Con B activo ejecutá `python3 /curso/01_turtlesim/referencias03/03_pose_OOP.py`, cortá con Ctrl+C y después ejecutá `python3 /curso/01_turtlesim/referencias03/04_color.py`.

</details>

<details>
<summary>¿La cola explica los saltos y el atraso?</summary>

En [el lector lento](clases/03.md#lento03) diez intervalos en 1,014 s dan unos 9,86 Hz. En movimiento, 29 × 0,048 + 13 × 0,056 = 2,120 u, compatibles con 265 pasos de 0,008 u. Con profundidad 1 puede quedar solo el dato más reciente mientras el lector duerme. Con profundidad 1000 puede atender poses viejas en orden. A tasas ideales, 19,05 s estiman cuándo se llena la cola y 16 s estiman cuánto historial abarca llena. Los 11,209 s hasta ver el primer cambio se contaron desde la primera impresión. Para medir demora desde la orden falta su marca temporal.

</details>

<details>
<summary>Después del intento · Contrastar el control de una unidad</summary>

En el [desafío](clases/03.md#desafio03), guardá x inicial una sola vez, incluso si vale cero. La meta absoluta queda una unidad más adelante. Restar la meta a la medición da el exceso, mientras que restar el inicio da el recorrido. Un error firmado de −0,008 cumple la tolerancia de 0,05, aunque indica sobrepaso.

[Ver controlador para TurtleSim](../curso/01_turtlesim/referencias03/08_control_distancia.py)

<!-- ejemplo03:08_control_distancia.py -->

Para comprobar la referencia, seguí la verificación externa de la clase y sustituí solamente la orden de C por `python3 /curso/01_turtlesim/referencias03/08_control_distancia.py`. El indicador `detenido` evita nuevos avances y resúmenes, aunque entren más poses. El programa espera Ctrl+C. Cada nueva instancia fija su propio origen. Si falta una pose no hay decisión nueva y el cero se envía una sola vez. Revisá el resultado con un observador independiente.

</details>

<a id="sol04"></a>

## 04 · Del script al paquete

[Actividad y consignas](clases/04.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Otra entrada válida es `'reloj = pulso_aula.pulso:main',`. Deben aparecer ambos. El enlace facilita editar Python, pero el registro requiere reconstrucción.

**Variante y comprobación.** Cualquier segundo nombre libre asociado al mismo módulo sirve. Si ya tenés un prefijo, identificá su origen. El listado sin restricciones también puede descubrir el ejercicio anidado.

**Error frecuente.** Encuentra latido sin cargar el segundo entorno. Buscá la ruta completa.

**Aceptación.** Contrastá prefix con los dos listados en una terminal limpia.

</details>

<a id="sol05"></a>

## 05 · Tiempo y estado

[Actividad y consignas](clases/05.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Esperá tasas cercanas a 5 y 10 Hz. Agregá `print(1000*(time.monotonic()-self.ultima))` tras la guarda. Investigá diferencias por planificación y carga.

**Variante y comprobación.** También sirve restar dos lecturas monotónicas en nanosegundos y dividir por un millón. La edad desde recepción no mide demora de red. El callback largo puede postergar trabajo listo.

**Error frecuente.** Llama latencia a 100 ms de período. ¿Dónde está el instante de emisión?

**Aceptación.** Revisá dos ventanas de 20 s y que la distancia deje de publicarse sin pose.

</details>

<a id="sol06"></a>

## 06 · Elegir una interfaz

[Actividad y consignas](clases/06.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Usá `from curso_interfaces.msg import Medida`, callback `def mostrar(m): print(m.distancia)` y `nodo.create_subscription(Medida, '/lectura', mostrar, 10)`. Verificá remaining y resultado SUCCEEDED por separado.

**Variante y comprobación.** Para una consulta breve sirve un servicio, para imágenes un tópico y para calibrar con progreso una acción. Podés usar otros protocolos si identificás metas, respuesta y cancelación. El lector debe mantener spin.

**Error frecuente.** Interpreta aceptación como llegada. Buscá el último estado.

**Aceptación.** Contrastá tres mensajes con echo y justificá servicio para consulta, acción para trabajo cancelable.

</details>

<a id="sol07"></a>

## 07 · Dos sensores

[Actividad y consignas](clases/07.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

La tupla `('este', 'oeste', 'sur')` agrega /sur/sensor. Un nombre absoluto evita el prefijo de zona.

**Variante y comprobación.** Al empezar, este y oeste dan 2.0. Tras el cambio dan 3.0 y 2.0. Al reiniciar vuelven a 2.0. También vale parametrizar la lista de zonas si cada una conserva su propio nodo y tópico.

**Error frecuente.** Lee el nombre previo al remapeo. Compará el nombre resuelto con la lista.

**Aceptación.** Comprobá recepción en ambas zonas y repetí get tras reiniciar.

</details>

<a id="sol08"></a>

## 08 · Descubrimiento y calidad de servicio

[Actividad y consignas](clases/08.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

| Oferta ↓ / solicitud → | reliable | best_effort |
|---|---|---|
| reliable | compatible | compatible |
| best_effort | incompatible | compatible |

El escritor debe cubrir la garantía solicitada. La compatibilidad no asegura que ya haya una publicación. Con historia de profundidad uno, el lector transient_local puede recibir 1 antes de pulsar Enter. El volatile empieza con 2. Ambos deben recibir 2 en vivo si permanecen conectados. Usá `from rclpy.qos import QoSProfile, ReliabilityPolicy` y `QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)`.

**Variante y comprobación.** También vale cambiar solo la solicitud a best_effort ante oferta best_effort. Justificá el costo de renunciar a reintentos. Al cerrar el escritor se pierde su historia local. Una espera agotada, aislada, no identifica la causa.

**Error frecuente.** Atribuye la historia a reliable. Fijá la fiabilidad y mirá los números.

**Aceptación.** Contrastá tabla, perfiles e identificadores antes y después de Enter.

</details>

<a id="sol09"></a>

## 09 · Registrar y reproducir

[Actividad y consignas](clases/09.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

`print(n/d if d > 0 else 'sin intervalo')`. Contrastá ráfagas de cmd_vel con pose periódica. Un evento grabado carece de la llamada que modificó el parámetro.

**Variante y comprobación.** Para llegadas a 0, 1, 2 y 6 s, tres intervalos en seis segundos dan 0,5 Hz. Usá N/duración como densidad sobre una ventana declarada. Para estudiar pausas compará intervalos máximos y dispersión. La reproducción aislada no recalcula la trayectoria.

**Error frecuente.** Calcula tantos intervalos como muestras. Marcá las separaciones en papel.

**Aceptación.** Contrastá tamaño y conteos. A media velocidad se espera aproximadamente la mitad de Hz en una ventana suficiente.

</details>

<a id="sol10"></a>

## 10 · Marcos y tiempo

[Actividad y consignas](clases/10.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Con `from math import sin, cos`, usá `(-x*cos(a)-y*sin(a), x*sin(a)-y*cos(a), -a)`. La inversa da (0,1) y yaw negativo. Con yaw cero da (−1,0).

**Variante y comprobación.** Otra vía es componer matrices homogéneas y obtener identidad. Verificá unidades y ángulo inverso. Para una imagen usá el instante de adquisición si hay historia temporal suficiente.

**Error frecuente.** Solo niega la traslación. ¿En qué ejes está escrita?

**Aceptación.** Componé directa e inversa sobre un punto y verificá que recuperás el original.

</details>

<a id="sol11"></a>

## 11 · Del dibujo al modelo

[Actividad y consignas](clases/11.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Agregá el argumento

```xml
<xacro:arg name="yaw" default="0"/>
```

y usá `rpy="0 0 $(arg yaw)"`. En el original se espera (0.20,0,0.07) y orientación identidad. Distinguí el origen visual del origen del joint.

**Variante y comprobación.** También podés parametrizar rpy completo si los otros dos ángulos quedan en cero. Comprobá con TF, no solo con la apariencia. El radio visual no desplaza el marco.

**Error frecuente.** Desplaza el visual con TF intacto. Ubicá la unión padre e hijo.

**Aceptación.** Verificá 0,10 m de diferencia horizontal y z constante.

</details>

<a id="sol12"></a>

## 12 · Ver y simular

[Actividad y consignas](clases/12.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Por ejemplo `rgba="0.8 0.2 0.1 1"`. TF debe permanecer idéntico. Distinguí una escena disponible de una ventana dibujada.

**Variante y comprobación.** Podés leer la odometría con echo aunque la vista en map falle. Si trabajás sin pantalla, distinguí disponibilidad del servidor, renderizado y entrega. Cambiar rgba modifica la apariencia.

**Error frecuente.** Atribuye la física a RViz. Seguí el origen de la odometría.

**Aceptación.** Restaurá base_link o, sin pantalla, distinguir estado de escena de recepción ROS.

</details>

<a id="sol13"></a>

## 13 · Control de posición sobre X

[Actividad y consignas](clases/13.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Con 1 u/s durante 3,3 s el modelo ideal predice −0,3 u de error. Verificá que las cuatro corridas arranquen en la misma x y distinguí sobrepaso máximo de error final. Para 2 u los tiempos son 2 y 2,2 s. En cada paso con rumbo cero se integra x sumando v Δt. Si gira, la componente horizontal pasa a ser v cos(theta).

**Variante y comprobación.** Con meta 4 u, posición 4,3 u y ganancia 2/s, v = 2 × (4 − 4,3) = −0,6 u/s. También vale comparar varias repeticiones por estrategia con el mismo reset. El error final no revela por sí solo un cruce anterior.

**Error frecuente.** Compara distintas metas. Revisá la primera fila de cada CSV.

**Aceptación.** Contrastá sobrepaso y error con signo. En una corrida local, 3 s dio +0,008 u frente a +0,078 u con 2/s. Ambos errores entran en la banda de ±0,08 u.

</details>

<a id="sol14"></a>

## 14 · Llegar y detectar fallos

[Actividad y consignas](clases/14.md)

<details>
<summary>Ver solución, variante y comprobación</summary>

Contrastá con ley.py de referencia y ensayá el banco. Esperá salida a 0,5 s desde la última válida y monitor sin actualización a 2 s. El monitor vuelve solo. El controlador vencido requiere reinicio.

**Variante y comprobación.** Consultá el [contrato](../curso/05_integrador/README.md) y la [ley de referencia](../curso/05_integrador/ley.py) tras tu intento. Verificá la última muestra de cada punto con distancia ≤ 0,08 u. Sin primera pose válida el plazo es 5 s. Un NaN exige cero y no renueva el plazo. Podés usar otra normalización angular equivalente si respeta el contrato y el giro corto.

**Error frecuente.** Afirma que el CSV demuestra frenado. ¿Quién escucha Twist?

**Aceptación.** Contrastá la ruta de la ley, la última muestra de cada una de las cuatro metas y el cero del observador.

</details>

<a id="refcurso"></a>

## Referencia de laboratorio

<details>
<summary>Ver resultados de ensayos anteriores y cómo contrastarlos</summary>

En una corrida local sin pantalla el centro medido fue (5,544445, 5,544445). Tras avances se leyó x=8,520445. En otro ensayo nominal de cuatro metas el último error fue 0,07827 u a los 8,777 s. Son ejemplos medidos en condiciones distintas. Para comparar estrategias usá el protocolo de 13.

Para validar escritorio desde una copia limpia, seguí [inicio](../README.md), verificá la ventana y el movimiento por teclado en 02, las aristas en make grafico, el estado en rqt_console de 09, el árbol y la odometría de 12 y la curva en rqt_plot de 14. Para consola repetí el [banco](../curso/05_integrador/README.md).

</details>
