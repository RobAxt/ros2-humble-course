# 02 · ¿Cuándo se escribió ese mensaje?

En la [Clase 02](../../../docs/clases/02.md) observás quién publica una pose y cómo cambia el rumbo. Para estas prácticas partimos del entorno de la [Clase 01](../../../docs/clases/01.md). Desde la raíz del proyecto en 🖥️ la PC, con el servicio iniciado y el laboratorio libre, entrá con `make aula` en cada terminal 🐳 que necesites. Las órdenes siguientes se ejecutan en el contenedor, salvo donde indiquemos PC.

## Práctica esencial · ¿Qué ángulo estoy viendo?

Alcanza con saber definir una función de Python e identificar quién publica `/turtle1/pose`. Prepará tu `mi_grados.py` a partir de la plantilla en radianes como indica la clase. Es tu copia local. Con `make sim` y `make mando` en dos terminales de la PC, en otra terminal 🐳 probá

```bash
cd ~/ros2_ws/practicas/02
python3 mi_grados.py
```

Después de tu intento podés ejecutar `python3 grados.py` en la misma carpeta para comparar con la [referencia](grados.py). Cerrá cada lector con Ctrl+C. El nodo `/lector_pose` usa `rclpy` y `turtlesim/msg/Pose` con profundidad 1. Imprime x e y en unidades del simulador y convierte θ de radianes a grados. Un rumbo de 2,016 rad debería aparecer como 115,51°. No recibe parámetros propios ni genera archivos. Leer una pose no envía una orden ni demuestra que se hayan procesado todas las muestras.

Con eso alcanza para seguir a la clase siguiente. Si te llamó la atención que un mensaje pueda aparecer apenas abrís un lector, podemos investigar dos tiempos distintos.

## Profundización opcional · ¿El mensaje ya existía?

[analisis_qos.py](analisis_qos.py) lee una captura de `/rosout`, el canal donde los nodos publican registros. Agrupa por nombre de nodo y compara la marca de cada registro con un instante de referencia. Necesitás reconocer un tópico y una marca de tiempo. Usa PyYAML en el entorno del curso. El lector de consola captura `rcl_interfaces/msg/Log`. El analizador trabaja después sobre los dos archivos locales, sin nodo propio, parámetros ni archivos de salida. Imprime una tabla y un resumen.

Con el servicio iniciado, abrí dos terminales mediante `make aula` desde la raíz en la PC. En 🐳 A dejá un emisor funcionando unos segundos.

```bash
ros2 run demo_nodes_cpp talker
```

En 🐳 B guardemos la hora en nanosegundos y escuchemos el canal unos segundos. Pedimos durabilidad `transient_local` para poder recibir también registros conservados por publicadores compatibles que sigan activos. El bloque evita sobrescribir los archivos de entrada. Si alguno existe, conservá tus datos y usá otra instancia de laboratorio o analizá la captura previa si los dos archivos corresponden al mismo ensayo.

```bash
(
  set -C
  if [[ ! -e /tmp/inicio.txt && ! -e /tmp/captura.yaml ]]; then
    date +%s%N > /tmp/inicio.txt &&
    timeout -s INT 8s ros2 topic echo /rosout --qos-durability transient_local > /tmp/captura.yaml
  else
    echo "Ya hay archivos de una captura en /tmp."
  fi
)
```

El plazo de ocho segundos cierra el lector y puede devolver el estado 124. Terminá el emisor en A con Ctrl+C. En B, con ambos archivos del mismo ensayo, ejecutá

```bash
cd ~/ros2_ws/practicas/02
python3 analisis_qos.py
```

Buscá el signo de `Tiempo (s)`. El programa resta el instante de referencia a la marca del mensaje y divide por mil millones. Un valor de −0,2 s significa que el registro se escribió 200 ms antes de la referencia. Cuenta como histórico. Un valor cero o positivo cuenta como nuevo, incluso si se escribió mientras arrancaba el lector.

El resumen separa ambos grupos por nodo. Si solo ves encabezados, revisá si hubo publicaciones y si la captura tiene datos. Si faltan históricos, comprobá que el emisor seguía activo y revisá su durabilidad en `ros2 topic info /rosout -v`. La [Clase 08](../../../docs/clases/08.md) vuelve sobre la calidad de servicio (QoS). Comparar estas marcas requiere relojes compatibles y no mide cuánto tardó el mensaje en llegar.

## Experimento avanzado · ¿Cuánto separa los dos registros?

Si ya identificás emisor, receptor y mensajes de registro, podemos medir el intervalo entre lo que registra quien envía y lo que registra quien recibe. [ensayo_latencia.py](ensayo_latencia.py) inicia sus propios nodos de demostración, observa `/rosout` y empareja los registros por número de mensaje. Necesitás `demo_nodes_cpp` y `demo_nodes_py` en el aula. Podés verificar su presencia con `ros2 pkg prefix` seguido del nombre de cada paquete.

En 🐳 B, con los ensayos anteriores cerrados, probá una ronda breve.

```bash
cd ~/ros2_ws/practicas/02
python3 ensayo_latencia.py --segundos 5 --repeticiones 1
```

Son cinco segundos de medición **por combinación**, más el calentamiento y la espera final. El programa cambia el orden de los casos por ronda. `--segundos` acepta enteros desde 5 y `--repeticiones` desde 1. Sin argumentos hace tres rondas de 60 segundos por caso. El observador se suscribe a `/rosout` con fiabilidad reliable, durabilidad volatile y profundidad 100. Cada pareja de demos usa un tópico propio para sus textos. El script guarda también los archivos `.log` de cada proceso.

| Caso | Emisor | Receptor |
|---|---|---|
| A | C++ | Python |
| B | C++ | C++ |
| C | Python | C++ |
| D | Python | Python |

En la carpeta actual aparece `latencia_<instante>`. Los resultados quedan locales. Empezá por `resumen.csv` y mirá cuántos pares hubo antes de comparar las medias. En `muestras.csv` podés reconstruir cada diferencia en milisegundos restando las marcas en nanosegundos y dividiendo por un millón. Un registro sin pareja no demuestra por sí solo que se perdió el mensaje original.

En `comparacion.svg` cada punto representa la media de una repetición y cada barra promedia las repeticiones con igual peso. Compará B con C para cambiar solo el emisor. Una sola ronda sirve para probar el montaje. Para sacar conclusiones mirá también la dispersión y el percentil 95. El intervalo incluye la ejecución de los nodos y el momento en que escriben sus registros. No aísla el tiempo de red ni determina qué lenguaje es más rápido en general.

Si el ensayo se interrumpe por falta de pares o tiempos negativos, conservá los archivos y contrastá los identificadores de `muestras.csv` con los logs del emisor y receptor. Las capturas y logs pueden contener datos de tu sesión. Revisalos antes de compartirlos.

## Experimento avanzado · ¿Llegamos antes del próximo ciclo?

Si ya entendés qué es un callback y cómo pasar de Hz a períodos, probá separar lo que tardamos en empezar a publicar de lo que transcurre después. [barrido_frecuencia.py](barrido_frecuencia.py) crea dos procesos Python locales con `rclpy`. Un temporizador del emisor publica `std_msgs/msg/Int64MultiArray` con ID y marca monotónica. El receptor toma otra marca al entrar al callback. Usan un tópico único con prefijo `/laboratorio_frecuencia_`, `KEEP_LAST` de profundidad 100, `RELIABLE` y `VOLATILE`. No hace falta abrir la tortuga.

En 🐳, sin otros ensayos activos, esta orden reproduce las condiciones programadas de la corrida de referencia. Los resultados dependen del equipo y su carga.

```bash
cd ~/ros2_ws/practicas/02
python3 barrido_frecuencia.py --hz 10 100 1000 --segundos 10 --rondas 1
```

| Opción | Valores enteros | Predeterminado |
|---|---|---|
| `--hz` | Una o más frecuencias de 1 a 2.000 Hz | 10, 50, 100, 200, 500 y 1.000 |
| `--segundos` | 1 a 300 por frecuencia | 15 |
| `--rondas` | Desde 1 | 1 |

El ensayo espera a descubrir al receptor y excluye el calentamiento de dos segundos. Emite como máximo una vez por intervalo y no compensa un intervalo perdido con una ráfaga. Si el receptor aparece repetido para un ID, el análisis usa su primera marca.

Dentro de `latencia_frecuencia_<instante>`, en el directorio de ejecución, encontrás `resumen.csv`, una captura `*_rx.csv` de ID y marca de entrada por caso y un CSV por caso con las tres marcas, las demoras y el estado. El resumen calcula sus percentiles sobre **envío a callback**. Para la demora total restá `previsto_ns` de `callback_ns` y dividí por un millón para obtener ms.

En la referencia, el ID 3392 a 1.000 Hz tardó 0,512740 ms desde el envío. Sumale 0,817496 ms de atraso inicial. Superó su plazo aunque llegó. Si ves `sin_envio`, faltó la marca del emisor. `sin_recepcion` indica que no se registró entrada para un envío. `tarde` significa que el callback empezó en el límite del ciclo siguiente o después. Ningún estado identifica por sí solo la causa ni demuestra el tiempo de actuación física.

### Cómo volver a dibujar las figuras 13 a 17

En 🖥️ la PC, desde la raíz del proyecto, `python3 scripts/figuras02.py` regenera solo los SVG con la biblioteca estándar y el [resumen de referencia](../../../docs/datos/demoras02.json). El manual se compila aparte con `python3 scripts/manual.py`. Ninguno inicia una campaña.

Las claves principales del JSON indican Hz. Los tiempos están en ns. `n` cuenta ciclos. `recepcion` resume envío a callback y `total` resume inicio previsto a callback. Los percentiles toman la posición redondeada hacia arriba, sin interpolar. A 1.000 Hz, `tardios` guarda por ID el par [atraso, recepción], `intervalos` la diferencia con el callback anterior y `histograma` los conteos de demoras totales en bandas de `ancho` ns a partir de cero, con límite superior excluido.

Si conservás la corrida original, `python3 scripts/figuras02.py --extraer RUTA_DE_LA_CORRIDA` imprime el resumen sin tocar los CSV. La extracción es específica de la primera ronda completa de 10 s a 10, 100 y 1.000 Hz. Los SVG publicados corresponden a esa referencia.

[📄 Informe experimental — Demoras en ROS 2 y teleoperación de un robot humanoide](../../../docs/informes/Demoras-ROS2-Teleoperacion.pdf). Los ensayos son locales. El informe propone cómo estudiar después la respuesta mecánica y el retorno de video de un humanoide.
