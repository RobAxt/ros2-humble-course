# 02 · ¿Cuándo se escribió ese mensaje?

**Práctica fundamental.** En la [Clase 02](../../../docs/clases/02.md) observás quién publica la pose y cómo cambia el rumbo. Tu adaptación del lector queda en `02/grados.py`, una copia local que creás durante la clase. Con la tortuga activa, en 🐳 ejecutá `python3 ~/ros2_ws/practicas/02/grados.py`. Un cuarto de vuelta desde cero debería cambiar el rumbo unos 90°. Terminá con Ctrl+C.

Con eso alcanza para seguir a la clase siguiente. Si te llamó la atención que un mensaje pueda aparecer apenas abrís un lector, podemos investigar dos tiempos distintos.

## Profundización opcional · ¿El mensaje ya existía?

[analisis_qos.py](analisis_qos.py) lee una captura de `/rosout`, el canal donde los nodos publican registros. Agrupa por nombre de nodo y compara la marca de cada registro con un instante de referencia. Usa PyYAML en el entorno del curso.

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

Ahora nos interesa el intervalo entre lo que registra quien envía y lo que registra quien recibe. [ensayo_latencia.py](ensayo_latencia.py) inicia sus propios nodos de demostración, observa `/rosout` y empareja los registros por número de mensaje. Necesitás `demo_nodes_cpp` y `demo_nodes_py` en el aula. Podés verificar su presencia con `ros2 pkg prefix` seguido del nombre de cada paquete.

En 🐳 B, con los ensayos anteriores cerrados, probá una ronda breve.

```bash
cd ~/ros2_ws/practicas/02
python3 ensayo_latencia.py --segundos 5 --repeticiones 1
```

Son cinco segundos de medición **por combinación**, más el calentamiento y la espera final. El programa cambia el orden de los casos por ronda. Sin argumentos hace tres rondas de 60 segundos por caso.

| Caso | Emisor | Receptor |
|---|---|---|
| A | C++ | Python |
| B | C++ | C++ |
| C | Python | C++ |
| D | Python | Python |

En la carpeta actual aparece `latencia_<instante>`. Los resultados quedan locales. Empezá por `resumen.csv` y mirá cuántos pares hubo antes de comparar las medias. En `muestras.csv` podés reconstruir cada diferencia en milisegundos restando las marcas en nanosegundos y dividiendo por un millón. Un registro sin pareja no demuestra por sí solo que se perdió el mensaje original.

En `comparacion.svg` cada punto representa la media de una repetición y cada barra promedia las repeticiones con igual peso. Compará B con C para cambiar solo el emisor. Una sola ronda sirve para probar el montaje. Para sacar conclusiones mirá también la dispersión y el percentil 95. El intervalo incluye la ejecución de los nodos y el momento en que escriben sus registros. No aísla el tiempo de red ni determina qué lenguaje es más rápido en general.

Si el ensayo se interrumpe por falta de pares o tiempos negativos, conservá los archivos y contrastá los identificadores de `muestras.csv` con los logs del emisor y receptor. Las capturas y logs pueden contener datos de tu sesión. Revisalos antes de compartirlos.
