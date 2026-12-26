# 🟣 Laboratorios opcionales

[Índice](CURSO.md) · Hacelos después de 09. Usá solo tráfico propio y datos de la práctica.

## Del mensaje al transporte

DDS puede intercambiar datos mediante RTPS (Real-Time Publish-Subscribe). Repetí 08 en el aula local. Si ya contás con Wireshark y permisos de captura, elegí loopback en una máquina de laboratorio exclusiva, filtrá la vista con `rtps`, iniciá el publicador y después el lector. Detené la captura en diez segundos. Separá anuncios de descubrimiento y datos por instante y tamaño. La memoria compartida puede evitar que veas paquetes de datos. No cambies permisos globales ni compartas capturas.

## Telemetría y latencia

Tomá [pulso](../curso/02_telemetria/pulso.py) como base. En dos procesos de la misma máquina, enviá una secuencia y time.monotonic_ns() en un UInt64MultiArray y restá el sello al entrar en el callback receptor. Dividí por un millón para milisegundos. Reuní 100 observaciones y compará mediana y percentil 95 con y sin impresión por pantalla. Incluye esperas de ejecución. Entre máquinas necesitás relojes comparables. Pose por sí sola no mide esa latencia.

## Menos mensajes

RBE (Report By Exception) envía ante cambios. Probá con distancia en u y una banda muerta de 0,05 respecto de la última enviada. Sumá heartbeat, un envío periódico aun sin cambios. En el timer de 06_distancia.py, después de validar edad, ensayá esta condición inicializando ultima_enviada en None y t_envio en 0 en el constructor

```python
ahora = time.monotonic()
if (self.ultima_enviada is None or
        abs(self.distancia - self.ultima_enviada) >= 0.05 or
        ahora - self.t_envio >= 1.0):
    self.salida.publish(Float32(data=self.distancia))
    self.ultima_enviada = self.distancia
    self.t_envio = ahora
```

Reemplazá el publish original en una copia. Ejecutala con python3 y medí con hz en reposo y movimiento. Compará conteos con el envío periódico. Ese latido sería demasiado lento para el plazo de 0,5 s del control. No filtres la pose de entrada.

## Bolsas SQLite

En 🐳 B de 09 con la variable sesion definida, si el almacenamiento es sqlite3 guardá este contenido en ~/ros2_ws/consulta.py

```python
import sqlite3
import sys
from pathlib import Path
db = sqlite3.connect(Path(sys.argv[1]).resolve().as_uri() + '?mode=ro', uri=True)
for fila in db.execute("""SELECT topics.name, count(*),
    (max(timestamp)-min(timestamp))/1e9
    FROM messages JOIN topics ON topics.id=messages.topic_id GROUP BY topics.id"""):
    print(fila)
db.close()
```

Ejecutá `for f in "$sesion"/datos/*.db3; do python3 ~/ros2_ws/consulta.py "$f"; done`. Compará conteo y segundos entre primera y última recepción por tópico con bag info. Sumá los conteos de todos los fragmentos.
