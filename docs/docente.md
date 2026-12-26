# Guía docente y soluciones

[Índice](CURSO.md) · Pedí una predicción escrita antes de mostrar la referencia. En parejas, alterná quién ejecuta y quién verifica. Para recuperar una clase, repetí la evidencia con una única variable cambiada.

## 00 · Del mando a la medición

Los cambios son +1 y 0 u. Si falta algún extremo, devolvé desconocido antes de restar. Pedí justificar por qué la posición simulada reemplaza al estimador.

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

Validación con pasante pendiente. Probá primero 00–03, después 04 en un clon nuevo y finalmente 13–14. Dejá que intente cada paso antes de ofrecer la pista. Usá una ficha por clase y compará los tiempos con el [índice](CURSO.md) antes de ajustar la carga.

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
