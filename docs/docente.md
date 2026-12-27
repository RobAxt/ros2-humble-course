# Guía docente · Conducir el encuentro

## Tengo 20 minutos para preparar la clase

**Elegí la ficha** · [00](#aula00) · [01](#aula01) · [02](#aula02) · [03](#aula03) · [04](#aula04) · [05](#aula05) · [06](#aula06) · [07](#aula07) · [08](#aula08) · [09](#aula09) · [10](#aula10) · [11](#aula11) · [12](#aula12) · [13](#aula13) · [14](#aula14)

**Si mañana empezás por 00**, llevá dos cintas, una rueda de papel y la [imagen del desafío](figuras/00-meta.svg). Decí «El robot ya responde a Python. Le puedo pedir 1 m/s. ¿Qué programa escribirían para recorrer tres metros?». Esperá la propuesta de tres segundos. Antes de avanzar, escuchá si alguien distingue la velocidad que pidió de la que realmente tuvo. [Abrir la ficha 00](#aula00).

| Minutos de preparación | Qué dejar listo |
|--- | ---|
| 0–4 | Elegí la ficha y leé la apertura y «Cuándo avanzar». Decidí qué observación te permitiría avanzar. |
| 4–12 | Abrí la práctica y el recurso sugerido. Ensayá el cambio de una sola variable. Si el equipo falla, prepará la alternativa en papel. |
| 12–17 | Buscá en [soluciones](soluciones.md) una respuesta distinta de la tuya y elegí una repregunta. Guardá la solución antes de proyectar. |
| 17–20 | Elegí la comprobación de salida y prepará la [ficha piloto](evaluacion.md#piloto). |

Durante la clase dejá la ficha a tu lado y proyectá solo la práctica. Buscamos que puedan predecir, medir, programar y defender una decisión. Cuando alguien propone otra vía, pedile una observación que distinga las alternativas. Si necesitás ensayar, pedí «Leé [TUTOR.md](../TUTOR.md), la ficha y la clase. Simulá un alumno que confunde la orden con la medición y esperá mi intervención».

<a id="mapadocente"></a>

## Mapa de conducción

Cada encuentro tiene **120 min guiados estimados**. La última columna agrega el trabajo autónomo del [plan de 30 + 18 horas](CURSO.md). Instalación, descargas y compilación se miden aparte.

| Ficha | Capacidad observable | Requisito | Evidencia | Autónomo |
|--- | --- | --- | --- | ---:|
| [00](#aula00) | Defender la llegada a 3 m | Papel o editor | Hipótesis, lazo y traza | 30 min |
| [01](#aula01) | Recuperar el mismo archivo desde la PC y el aula | Terminal y permisos | Dos rutas y tres variables | 30 min |
| [02](#aula02) | Separar una orden de un cambio de pose | Aula verificada | Grafo y tres estados | 30 min |
| [03](#aula03) | Demostrar publicación desde otro proceso | Pose y Twist | Orden observada y contador | 60 min |
| [04](#aula04) | Localizar un ejecutable instalado | Scripts y workspace | Prefijo, dos nombres y pulso | 60 min |
| [05](#aula05) | Medir intervalos y detectar pose vieja | Relojes y callbacks | Dos ventanas y un corte | 60 min |
| [06](#aula06) | Elegir entre flujo, pedido y meta | Nodos y tipos | Tres lecturas y resultado del giro | 60 min |
| [07](#aula07) | Separar dos instancias y probar persistencia | Interfaz Medida | Tabla por zona y reinicio | 60 min |
| [08](#aula08) | Contrastar descubrimiento, fiabilidad e historia | Nombres resueltos | Matriz y dos identificadores | 60 min |
| [09](#aula09) | Reproducir entradas y medir cambios de ritmo | QoS y tiempos | Cuatro conteos y dos tasas | 60 min |
| [10](#aula10) | Invertir una transformación en el plano | Ángulos y coordenadas | Dos consultas en ambos sentidos | 60 min |
| [11](#aula11) | Vincular la unión del modelo con TF | Marcos e inversa | URDF y dos traslaciones | 60 min |
| [12](#aula12) | Distinguir visualización y simulación | URDF y TF | Árbol y odometría o traza acotada | 60 min |
| [13](#aula13) | Comparar dos controles desde el mismo origen | Pose, Twist y tiempo | Cuatro CSV y gráfica | 120 min |
| [14](#aula14) | Defender cuatro llegadas y una parada ante silencio | Ensayo de X y contrato | Código propio, CSV y Twist externo | 270 min |

### Preparación común del laboratorio · 01 a 14

**PC** significa terminal del anfitrión en la raíz del proyecto. **Aula** significa otra terminal de PC donde ejecutaste `make aula` y, adentro del contenedor, `cd ~/ros2_ws`. Cada letra identifica una terminal independiente. Los primeros 30 min de las fichas prácticas agrupan 20 de conceptos y 10 de predicción. Los últimos 30 agrupan 20 de programación y 10 de defensa. En 13 seguí su reparto específico de 25, 10, 40, 25 y 20 min. El [entorno](entorno.md) se instala antes del encuentro. La clase 01 muestra el procedimiento.

Desde 02, en PC comprobá `make iniciar`, `make diagnostico`, `make build` y `make nodos`. Esperá cero fallos y un aula libre antes de abrir los programas propios. Si aparecen nodos ajenos, suspendé la práctica. Solo usamos simulación. Con varios grupos en una PC turná la ejecución. Usá copias en practicas y seguí la práctica enlazada para los bloques completos. Las salidas de las fichas son expectativas. Una discusión en papel deja pendiente la verificación experimental.

Para cerrar, Ctrl+C en cada proceso, `exit` en cada aula y `make detener` en PC cuando haya terminado todo el grupo. Para el banco aislado seguí su [contrato](../curso/05_integrador/README.md).

<a id="aula00"></a>

## 00 · ¿Cómo sabemos que un robot se movió?

[Práctica 00](clases/00.md) · [Respuestas](soluciones.md#sol00) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Que puedan defender con qué evidencia aceptarían una llegada, qué supuesto fallaría y para qué conviene separar la medición, el control y el registro.

### 🧰 Antes de entrar al aula

Dos cintas, un disco con una marca, papel y la [clase abierta](clases/00.md). Sin comandos ni instalación. Si falla el proyector, trazá una recta de 0 a 3 m, una pared a 5 m del sensor y una línea de tiempo de tres segundos. Reservá las curvas hasta que el grupo anticipe qué espera ver.

### 💬 Cómo empezar

«Ya logramos que nuestro robot avance y se detenga desde Python. Podemos pedirle 1 m/s y queremos que su centro recorra tres metros. ¿Qué programa escribirían?»

Dejá unos segundos de silencio. Anotá la primera propuesta tal como salga. Si proponen medir de entrada, pedí comparar su solución con esperar tres segundos. La primera distinción que buscás es quién puede observar dónde quedó el robot.

### ⏱️ Secuencia sugerida

| Tramo | Qué mostrás y hacés | Qué hace el grupo y cómo seguir |
|--- | --- | ---|
| [A · 1–3](clases/00.md#movimiento00) · 25 min | 5 min de programa, 12 con [la rueda](figuras/00-rueda.svg) y 8 levantando el chasis. | Predicen la cuenta, marcan una vuelta y confrontan giro con traslación. Si el eje gira igual en el aire, ¿qué medir en el chasis? |
| [B · 4–8](clases/00.md#sensores00) · 25 min | 7 min de IMU, 8 para [dos historias](figuras/00-historias.svg) y 10 con [la pared](figuras/00-pared.svg). | Distinguen aceleración y velocidad, estiman 2,4 m y discuten el cero anterior al arranque. Conservá la objeción hasta reconstruir el transitorio. |
| [C · 9–12](clases/00.md#tiempo00) · 35 min | 10 min para el [pulso](figuras/00-muestreo.svg), 8 para el [cronograma](figuras/00-tiempos.svg) y 17 para el bucle. | Comparan los viajes, escriben la condición de parada y prueban una pared que siempre devuelve 5 m. ¿Qué pasa si la lectura bloquea el reloj? |
| [D · 13–15](clases/00.md#control00) · 20 min | 6 min con [los lazos](figuras/00-lazos.svg), 9 con [el freno](figuras/00-freno.svg), 5 para reducir la velocidad. | Ubican el signo del error y separan demora de frenado. Ahora hay que decidir quién ejecuta cada tarea. |
| [D · 16](clases/00.md#arquitectura00) · 15 min | 5 min para hilos y MQTT, 5 con [el grafo](figuras/00-ros.svg) y la grabación, 5 para simulación, pose y [la tortuga](figuras/00-tortuga.svg). | Reemplazan el LiDAR, contrastan grabación y simulación y retoman el reloj de recepción. Pedí una evidencia de movimiento independiente de la orden. |
| [Cierre autónomo](clases/00.md#cierre00) · 30 min | Dejá disponibles la autoevaluación y la bitácora. | Responden durante 20 min y en 10 min revisan su primera hipótesis. |

**El hilo que conviene sostener.** En 10 y 11 escribí 0⁻, 1, 2 y 3 s. En los cuatro instantes se registran 0 m/s². La primera lectura precede al arranque. A 1 Hz el pulso de 4 m/s² durante 200 ms cae entre lecturas. En otro ensayo se adquiere a 100 Hz, se publica y recibe a 50 Hz y se consulta solo el último dato a 1 Hz. De las 20 muestras del pulso llegan diez y se sobrescriben antes del cálculo. Un lote con marcas temporales puede conservar las diez. Preguntá cómo medir las llegadas y dejá la respuesta pendiente.

Recién en 16, después de presentar la tortuga y su pose, recuperá `ros2 topic hz /turtle1/pose`. La traza de la clase da 62,506 Hz o unos 16 ms entre recepciones del observador. Pedí explicar por qué desconoce la tasa interna. Si el controlador pide frenar antes, la grabación repite las entradas de ayer. En un simulador en lazo cerrado la orden nueva puede cambiar la posición siguiente.

<details>
<summary>¿Y si tengo solo 60 minutos o un grupo de 15?</summary>

Para una introducción abreviada, usá 10 min para el programa y la rueda suspendida, 10 para la IMU y la pared, 15 para los dos registros y el plazo, 5 para la inercia, 15 para la etapa 16 y 5 para defender una llegada. Dejá las cuentas detalladas y la práctica pendiente para otro encuentro. No equivale a completar las dos horas. Con 15 participantes, formá cinco tríos. En cada viaje una persona propone la orden, otra interpreta el instrumento y otra cuestiona el supuesto. Rotá esos papeles antes de la pared.

</details>

### 🧠 Cómo conducir la conversación

| Si proponen… | Intervención | Qué escuchar |
|--- | --- | ---|
| Tres segundos | ¿Y si cambia la carga? | La referencia no mide la velocidad real. |
| Contar vueltas | ¿Qué marcaría con las ruedas en el aire? | El cálculo supone rodadura sin deslizamiento. |
| Una IMU | ¿Qué marca el eje horizontal en un tren a velocidad constante? | Reposo y MRU pueden coincidir. |
| Un LiDAR | ¿Qué pasa si se mueve la pared? | La geometría y la referencia importan. |
| Frenar sobre la cinta | ¿Dónde terminará cuando se detenga? | Espera e inercia suman recorrido. |
| Hilos y MQTT | ¿Qué debe mantenerse si cambiamos de sensor? | Formato, unidades y tiempo permiten reutilizar herramientas. |

### ⚠️ Dificultades frecuentes

Si aparece −5 u en un intervalo sin dato, tapá un extremo y pedí identificar los dos valores que se restaron. Si esperan exactamente 3 m, pasá de 2,99 a 3,01. Si atribuyen la parada al supervisor, pedí seguir su flecha hasta el motor. [Pistas adicionales y variantes](soluciones.md#sol00).

### 🚦 Cuándo avanzar

Pedí que distingan pedido y medición, cierren el lazo con una referencia y reconozcan un límite de su prueba. Si falta una de las tres piezas, repetí el ensayo con el chasis quieto y las ruedas girando.

### 🔬 Comprobación

La pared retrocede medio metro durante el viaje. Si el alcance disminuye tres metros, ¿qué desplazamiento defenderían respecto del piso? Escuchá si fijan la dirección de la pared antes de sumar.

### 🏁 Cierre

Volvé al programa inicial. ¿Qué registro pedirían para creer el mensaje «Objetivo alcanzado»? En 01 habrá que conseguir que esa evidencia siga disponible al cerrar la terminal.

### 📝 Después de clase

Registrá el primer cambio de hipótesis y el minuto en que ocurrió. [Ficha piloto](evaluacion.md#piloto) · [Intervenciones opcionales](soluciones.md#rutasdoc).

<details>
<summary>Cómo acompañar las dudas y qué se observó en la tutoría</summary>

### Cómo acompañar la lectura

Dejá dos marcas a la vista durante toda la clase. Cada vez que aparezca un instrumento nuevo, volvé a señalar la segunda y preguntá qué puede afirmar ahora el programa sobre esa marca. Dejá tiempo para pensar, incluso si nadie quiere escribir. Si el silencio se alarga, ofrecé una pista que pueda probar con el dibujo. Evitá mostrar de antemano la curva que resuelve la pregunta.

Cuando aparezca una respuesta parcialmente correcta, guardala en la hoja. Por ejemplo, ante «va a oscilar siempre igual», separá las dos predicciones. Primero comprobá si cambia de lado. Después pedí que compare la distancia a la cinta en dos regresos. Dejá que busque una ganancia para la cual su idea original sí funcione. Si la dificultad está en el álgebra, tapá el producto del último término hasta que reconozca la resta que ya conoce.

Aprovechá experiencias de instrumentación. Una pantalla que sigue actualizándose con un sensor congelado permite recuperar el arranque que se perdió entre muestras. Preguntá qué reloj mirarían en cada caso. Para llegar a ROS 2, dejá que propongan su propia organización, incluso con hilos y MQTT, y recorran una lectura desde el instrumento hasta el motor antes de dar nombres a las conexiones.

En la etapa 16, dale tiempo a la solución con Python y MQTT. Si el grupo puede explicar cómo sumaría una pantalla sin tocar el sensor, ya tiene una base para reconocer el mismo patrón en ROS 2. Planteá el cambio de metros a centímetros antes de nombrar la interfaz. Para cerrar, recuperá la prueba de campo. Si un controlador nuevo frena antes al reproducir una grabación, ¿qué hará la siguiente lectura de la pared? La evidencia de comprensión es que el grupo distinga comparar órdenes con las mismas entradas de cambiar una trayectoria simulada. Reservá unos 15 de los 35 minutos del bloque D para este desenlace.

El relato principal llega a la tortuga, la autoevaluación y la bitácora antes del mapa de profundizaciones. Los desplegables sirven para contrastar una hipótesis o rehacer una cuenta. Quien estudia solo debería poder volver al hilo siguiendo las dos marcas. En el piloto, registrá dónde tuvo que retroceder porque faltaba una explicación y dónde volvió por curiosidad. Son dos señales distintas.

### Registro pedagógico de la tutoría de 00

La conversación dejó una pista para enseñar esta clase. El estudiante podía proponer una arquitectura y, al mismo tiempo, necesitar que se detuviera la deducción en un cambio de signo. Alterná el dibujo, una cuenta con unidades y una predicción. Abrí la respuesta solo después de escuchar el argumento. Las observaciones siguientes corresponden a la tutoría. Las actividades de comprobación son propuestas para la próxima sesión.

- **Matemática.** Pidió volver al paso que produce 1 − KpT. Anticipó oscilación sostenida cuando el factor era −0,5 y luego identificó la ganancia de 20 s⁻¹. Calculó correctamente el límite de 7,5 Hz pero lo atribuyó a Nyquist. Pedí separar el origen de cada desigualdad.
- **Instrumentación.** Cuestionó el signo del delta de alcance. Reconoció dos explicaciones para una discrepancia y la dificultad de distinguir reposo de MRU con la IMU. Propuso frenar o invertir para observar el transitorio. Conservá esa idea como simulación, exigiendo escribir primero la velocidad inicial.
- **Control y software.** La preocupación por datos viejos abrió la discusión sobre recepción y adquisición. Propuso hilos y MQTT para desacoplar tareas. Pedí que contraste el caso de un sensor que repite datos con el de un callback que deja de ejecutarse.
- **Comunicaciones.** La hipótesis de broadcast permitió introducir multicast. La propuesta de fijar tipos antes de transmitir permitió distinguir caracteres, tipo numérico y semántica de una temperatura. Pedí un ejemplo de error silencioso además de una excepción.

</details>

<a id="aula01"></a>

## 01 · Un entorno reproducible

[Práctica 01](clases/01.md) · [Respuestas](soluciones.md#sol01) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Recuperar el mismo archivo desde la PC y el aula.

### 🧰 Antes de entrar al aula

PC A, desde la raíz, pedí `pwd`, `ls`, `make pruebas`, `make iniciar`, `make estado`, `make diagnostico`, `make build` y `make nodos` de a uno. Esperá servicio humble activo, cero fallos, dos paquetes compilados y dominio libre. Si falla, trabajá con los dos montajes de [Compose](../compose.yaml) y retomá la prueba después.

### 💬 Cómo empezar

«Guardaste el programa adentro y mañana te cambian el contenedor. ¿Dónde lo buscarías?» Esperá que señalen una carpeta concreta antes de dibujar el montaje.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá el esquema de carpetas. Cada pareja predice qué vería en A al escribir en B. |
| 30–75 | PC B abre `make aula`. Dentro de B pedí `echo "$ROS_DISTRO $ROS_DOMAIN_ID $ROS_LOCALHOST_ONLY"`. En `humble 25 1`, humble identifica la distribución, 25 el dominio y 1 la comunicación local al equipo. Que ejecute `cd ~/ros2_ws`, `mkdir -p practicas` y `mktemp practicas/prueba.XXXXXX`. El estudiante anota el nombre y sale con `exit`. En la PC A lo busca con `ls ros2_ws/practicas`. |
| 75–90 | En equipo propio, con procesos cerrados, A hace `make detener` y `make iniciar`. B reabre con `make aula`, repite el echo de las tres variables y ejecuta `ls ~/ros2_ws/practicas`. Desde /tmp probá una ruta relativa para explicar un fallo. |
| 90–120 | Pedí leer ROS_DISTRO en entorno.py con y sin variable. Que defienda por qué el mismo archivo se ve desde dos rutas. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| Cerrar B borra el archivo | ¿Qué podés abrir desde A con B cerrada? | Sesión y almacenamiento son cosas distintas. |
| Git lo guardó | ¿Cuál de los pasos creó un commit? | El montaje comparte los bytes en el momento. |

### ⚠️ Dificultades frecuentes

**Busca el archivo en /tmp.** Seguí el montaje desde la PC. Compará el mismo nombre tras reiniciar. Como comprobación gráfica aparte, identificá el renderizador en la salida de `make gpu` en PC.

### 🚦 Cuándo avanzar

Relaciona ./ros2_ws con /home/ubuntu/ros2_ws y explica humble, 25 y 1 tras reabrir. Si duda, escribí una palabra en el archivo único desde la PC y pedí leerla en B.

### 🔬 Comprobación

¿Dónde crearías una copia editable de un ejemplo de /curso y por qué?

### 🏁 Cierre

El archivo sigue allí. ¿Qué componentes aparecen solo mientras se ejecuta el simulador?

### 📝 Después de clase

Anotá qué ruta confundió y cuánto llevó la instalación aparte.

<a id="aula02"></a>

## 02 · Leer el grafo

[Práctica 02](clases/02.md) · [Respuestas](soluciones.md#sol02) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Separar una orden de un cambio de pose.

### 🧰 Antes de entrar al aula

PC B `make sim`, C `make mando`. Esperá ventana y foco en C. Si no hay pantalla, usá la [traza de cuatro filas](clases/00.md#arquitectura00) para clasificar intervalos y dejá pendiente medir la tasa.

### 💬 Cómo empezar

«Giro en el lugar. ¿Qué campo esperás que cambie?» Dejá que elijan un campo antes de pulsar una tecla.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Reservá los primeros diez minutos para la experiencia inicial de 02. Aula A compara `ros2 node list` y `ros2 topic list -t` antes y después de abrir B y C. Dibujá las flechas y pedí predicciones para giro y avance. |
| 30–75 | En A alterná `ros2 topic echo /turtle1/pose --once` y `ros2 topic echo /turtle1/cmd_vel`. El grupo pulsa ← y ↑ por separado en C, registra x, y, theta y mide diez segundos con `ros2 topic hz /turtle1/pose`. |
| 75–90 | Retirá el foco de C y recuperalo. Contrastá `ros2 topic info /turtle1/pose -v` con y sin otro lector. Mostrá el grafo con PC D `make grafico`. |
| 90–120 | Pedí convertir theta a grados en grados.py y defender qué siguió llegando en reposo. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| Suben los Hz al acelerar | ¿Qué unidad tiene linear.x? | Frecuencia de mensajes y rapidez se miden por separado. |
| No hay orden porque falló el simulador | ¿Dónde está el foco y quién sigue publicando? | Una pose repetida aporta información. |

### ⚠️ Dificultades frecuentes

**Dibuja echo como emisor de Pose.** Mirá qué contador cambia. Al cerrarlo baja el número de lectores. El simulador sigue publicando.

### 🚦 Cuándo avanzar

Distingue reposo, giro y avance con dos poses y una orden. Si falta, aislá un giro puro y compará theta.

### 🔬 Comprobación

Con dos lectores de pose, cerrá uno. ¿Qué conexión debería sobrevivir?

### 🏁 Cierre

La flecha representa un mensaje enviado. ¿Alcanza con construirlo en Python?

### 📝 Después de clase

Guardá el grafo antes y después y el foco que permitió recuperar el mando.

<a id="aula03"></a>

## 03 · Tu primer nodo

[Práctica 03](clases/03.md) · [Respuestas](soluciones.md#sol03) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Demostrar publicación desde otro proceso.

### 🧰 Antes de entrar al aula

PC A `make sim`, aula C `ros2 topic echo /turtle1/cmd_vel`. Esperá silencio hasta publicar. Sin simulador, C puede recibir igual. Sin aula, trazá las llamadas de [los scripts](../curso/01_turtlesim/README.md).

### 💬 Cómo empezar

«La consola imprime 0,7. ¿Quién más se enteró?» Dejá que propongan un test independiente.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá los scripts 01 y 02 de la práctica. El grupo marca qué operación sale del proceso y anticipa la salida de C. |
| 30–75 | En aula B copiá los ejemplos según 03. Dentro de practicas/nodos ejecutá `python3 01_movimiento.py` y `python3 02_publicar.py`. Compará con C. Cambiá linear.x a 0.4 en la copia y repetí. |
| 75–90 | Cerrá A y C. Que expliquen el aviso sin suscriptores y recuperen primero C. Mostrá cómo spin entrega trabajo a los lectores. |
| 90–120 | En 04_color.py contá invocaciones. Pedí demostrar la décima lectura aun con RGB fijo. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| Imprimir manda la orden | ¿Qué cambió en C al correr 01? | Construir en memoria difiere de publicar. |
| Color quieto implica silencio | ¿Dónde pondrías el contador respecto del filtro? | Cada callback cuenta aunque el valor se repita. |

### ⚠️ Dificultades frecuentes

**Presenta el print como recepción.** ¿Qué observa otro proceso? Exigí que echo indique el nuevo valor y revisá el contador con color constante.

### 🚦 Cuándo avanzar

Otro proceso muestra 0.4 y explica quién invoca recibir. Si duda, rodeá publish y la suscripción en archivos distintos.

### 🔬 Comprobación

¿Cómo mostrarías cada quinta pose aunque theta nunca cambie?

### 🏁 Cierre

Ya tenemos un emisor. ¿Cómo lo abrirías sin recordar su ruta?

### 📝 Después de clase

Registrá si separó salida local, entrega y movimiento.

<a id="aula04"></a>

## 04 · Del script al paquete

[Práctica 04](clases/04.md) · [Respuestas](soluciones.md#sol04) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Localizar un ejecutable instalado.

### 🧰 Antes de entrar al aula

Aula B `colcon list --base-paths src`. Esperá avances y curso_interfaces en el workspace principal. Si falla, seguí [setup.py](../ros2_ws/src/avances/setup.py) desde el nombre hasta main en papel.

### 💬 Cómo empezar

«El módulo existe. ¿Por qué una terminal dice que el paquete falta?» Esperá una hipótesis sobre rutas antes de nombrar el overlay.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá el esquema de 04. El grupo predice qué descubrirán colcon y una terminal nueva. |
| 30–75 | En B creá el workspace secundario y registrá latido según 04. Desde practicas/ws compilá con `colcon build --symlink-install --base-paths src`. En aula C desde ~/ros2_ws compará `ros2 pkg prefix pulso_aula` antes y después de `source practicas/ws/install/setup.bash`. |
| 75–90 | Dejá otra terminal sin cargar. Compará prefijos y los dos listados de colcon. Que identifiquen una instalación anterior sin borrarla. |
| 90–120 | Registrá un alias, recompilá y recargá. C ejecuta `ros2 run pulso_aula latido` y B escucha `ros2 topic echo /curso/pulso --once`. Defendé qué función llaman ambos nombres. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| El source cambia todas las ventanas | ¿Qué muestra una terminal nueva? | El entorno pertenece a la sesión. |
| Ya edité setup.py | ¿Qué lista ros2 pkg executables pulso_aula? | Registrar exige reconstruir. |

### ⚠️ Dificultades frecuentes

**Encuentra latido sin cargar el segundo entorno.** Pedí la ruta completa. Contrastá prefix con los dos listados en una terminal limpia.

### 🚦 Cuándo avanzar

Ubica dos comandos en el prefijo secundario y verifica un pulso. Si falta, seguí la cadena módulo, registro, instalación y entorno.

### 🔬 Comprobación

Si renombrás solo el ejecutable, ¿qué importación permanece igual?

### 🏁 Cierre

Encontramos el emisor. ¿Cada cuánto llega su pulso?

### 📝 Después de clase

Anotá qué terminal cargó cada entorno y cómo se detectó.

<a id="aula05"></a>

## 05 · Tiempo y estado

[Práctica 05](clases/05.md) · [Respuestas](soluciones.md#sol05) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Medir intervalos y detectar pose vieja.

### 🧰 Antes de entrar al aula

PC A `make sim`. Prepará la copia de 06_distancia.py indicada en 05. Sin aula, usá recepciones hipotéticas a 0, 90 y 200 ms para calcular dispersión.

### 💬 Cómo empezar

«El temporizador dice 0,2 s. ¿Qué medirías desde otra ventana?» Esperá que propongan un reloj y una unidad.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá la línea de tiempo de 05. El grupo ubica adquisición, recepción y callback y predice el efecto de reducir el período. |
| 30–75 | Aula B desde practicas/tiempo ejecuta `python3 06_distancia.py`. C usa `ros2 topic hz /curso/distancia` por 20 s. Repetí con 0.1 s y ventana nueva. Separá el ensayo de giro con 07_frecuencia.py a 10 y 5 Hz. |
| 75–90 | Cerrá A. Buscá la interrupción de distancia tras superar 0,5 s sin pose. Reabrí A y distinguí muestra nueva de número repetido. |
| 90–120 | Pedí imprimir edad en ms y justificar el reloj elegido con las dos ventanas. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| La media garantiza regularidad | ¿Cuánto separa los tres instantes de la ficha? | 90 y 110 ms promedian 100 ms. |
| Si duplico la tasa giro el doble | ¿Qué valor de giro lleva cada mensaje? | Contenido y cadencia son independientes. |

### ⚠️ Dificultades frecuentes

**Llama latencia a 100 ms de período.** ¿Dónde está el instante de emisión? Revisá dos ventanas de 20 s y que la distancia deje de publicarse sin pose.

### 🚦 Cuándo avanzar

Justifica 5 y 10 Hz ideales y documenta la dispersión y el corte. Si falta, contá intervalos entre marcas.

### 🔬 Comprobación

Un callback tarda 150 ms en un ejecutor de un hilo. ¿Qué puede pasar con el timer de 100 ms?

### 🏁 Cierre

La distancia llega periódicamente. ¿Cómo pedirías un giro con un final identificable?

### 📝 Después de clase

Guardá períodos, ventana y condición de carga.

<a id="aula06"></a>

## 06 · Elegir una interfaz

[Práctica 06](clases/06.md) · [Respuestas](soluciones.md#sol06) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Elegir entre flujo, pedido y meta.

### 🧰 Antes de entrar al aula

PC A `make sim`. Aula B `ros2 interface show curso_interfaces/msg/Medida` debe mostrar float32 distancia. Si falta el paquete, repasá el build y usá los tres diagramas de 06.

### 💬 Cómo empezar

«Quiero saber si el giro terminó. ¿Me alcanza con saber que aceptaron el pedido?» Esperá que distingan aceptación y resultado.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá los tres intercambios de 06. El grupo elige uno para crear, girar y medir. |
| 30–75 | Aula B llama /spawn con dos y envía RotateAbsolute con feedback según 06. Guardá aceptación, avance y estado final. Después B ejecuta `python3 /curso/02_telemetria/medida.py` y C `ros2 topic echo /lectura --once`. |
| 75–90 | Repetí Spawn con dos y mirá A. Cambiá solo el nombre y explicá por qué la acción necesita el nombre efectivo. |
| 90–120 | Adaptá el lector Python a Medida. Contrastá tres valores y defendé cómo pedir una calibración cancelable. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| Todo puede ir por tópico | ¿Cómo identificarías una meta y su cancelación? | Un protocolo propio también debe resolver el ciclo de vida. |
| Recibí el último feedback | ¿Qué estado final confirmó el servidor? | Progreso y resultado cumplen roles distintos. |

### ⚠️ Dificultades frecuentes

**Interpreta aceptación como llegada.** Buscá el último estado. Contrastá tres mensajes con echo y pedí justificar servicio para consulta, acción para trabajo cancelable.

### 🚦 Cuándo avanzar

Muestra tres recepciones y elige mecanismo por duración y respuesta. Si falta, ordená las flechas de la acción.

### 🔬 Comprobación

Elegí interfaz para consultar una vez la resolución de una cámara y para transmitir imágenes.

### 🏁 Cierre

Un lector funciona. ¿Cómo conectamos dos sensores con el mismo código?

### 📝 Después de clase

Registrá la decisión y la observación que la justificó.

<a id="aula07"></a>

## 07 · Dos sensores

[Práctica 07](clases/07.md) · [Respuestas](soluciones.md#sol07) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Separar dos instancias y probar persistencia.

### 🧰 Antes de entrar al aula

Aula A `ros2 launch /curso/02_telemetria/dos.launch.py`. Esperá /este/sensor y /oeste/sensor. Si falla, resolvé en papel [launch](../curso/02_telemetria/dos.launch.py) y [YAML](../curso/02_telemetria/sensor.yaml).

### 💬 Cómo empezar

«Cambiamos este a 3. ¿Qué leerá oeste mañana?» Pedí separar el instante actual del reinicio.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá nombres relativos y selector YAML. El grupo predice los dos tópicos efectivos. |
| 30–75 | Aula B revisa `ros2 topic list -t` y ejecuta `ros2 param set /este/sensor valor 3.0`. Contrastá ambos canales con echo y reiniciá solo A. |
| 75–90 | Probá /este/lectura con el límite de 5 s de 07. Seguí el remapeo hasta /este/distancia y compará el resultado. |
| 90–120 | Agregá sur en una copia de los tres archivos. Defendé cuáles valores vienen del archivo y cuáles del proceso. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| El YAML cambió | ¿Dónde se escribió en disco? | El cambio dinámico vive en el nodo. |
| Usaría nombres absolutos por zona | ¿Qué tendrías que editar al agregar sur? | Un nombre relativo permite reutilizar el módulo. |

### ⚠️ Dificultades frecuentes

**Lee el nombre previo al remapeo.** Compará el nombre resuelto con la lista. Comprobá recepción en ambas zonas y repetí get tras reiniciar.

### 🚦 Cuándo avanzar

Identifica dos nodos, canales y valores tras reiniciar. Si falta, volvé a leer el parámetro sin cambiarlo.

### 🔬 Comprobación

¿Qué se mezclaría si ambos publicaran directamente en /distancia?

### 🏁 Cierre

Los nombres coinciden. ¿Por qué aun así podría haber silencio?

### 📝 Después de clase

Guardá las tres columnas temporales y el nombre que generó dudas.

<a id="aula08"></a>

## 08 · Descubrimiento y calidad de servicio

[Práctica 08](clases/08.md) · [Respuestas](soluciones.md#sol08) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Contrastar descubrimiento, fiabilidad e historia.

### 🧰 Antes de entrar al aula

Aula A `ros2 doctor --report | grep -i middleware`. Prepará cuatro terminales de aula y la matriz de 08. Si no hay comunicación, representá escritor y lectores con tarjetas 1 y 2.

### 💬 Cómo empezar

«Veo ambos extremos y nadie recibe nada. ¿Qué compararías antes de tocar la red?» Esperá dos hipótesis.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá oferta y solicitud. El grupo predice las cuatro parejas sin cambiar el tópico. |
| 30–75 | En A publicá /q a 2 Hz según 08. B escucha con el límite de 6 s. C inspecciona `ros2 topic info /q -v` mientras B está activo. Cambiá un perfil por vez y completá la matriz. |
| 75–90 | Cerrá el emisor. A ejecuta `python3 /curso/02_telemetria/historia.py`. Con el escritor vivo abrí lectores tardíos de distinta durabilidad. D confirma dos lectores. Esperá 10 s antes de Enter y compará identificadores. |
| 90–120 | Adaptá pulso.py a best_effort con profundidad uno. Defendé qué distingue compatibilidad de historia. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| La red pierde todo | ¿Qué pasa si cambiás solo la solicitud? | Un lector puede pedir más de lo ofrecido. |
| Subiría la profundidad | ¿Qué recibió el lector volatile al llegar tarde? | Durabilidad y profundidad tienen funciones distintas. |

### ⚠️ Dificultades frecuentes

**Atribuye la historia a reliable.** Fijá la fiabilidad y mirá los números. Contrastá tabla, perfiles e identificadores antes y después de Enter.

### 🚦 Cuándo avanzar

Identifica la pareja incompatible y separa muestra retenida de muestra en vivo. Si falta, fijá la fiabilidad y repetí el ingreso tardío.

### 🔬 Comprobación

El escritor se cierra antes de abrir otro lector. ¿Quién conserva la muestra transient_local?

### 🏁 Cierre

Para conservar la prueba más allá de ese proceso necesitamos un registro.

### 📝 Después de clase

Anotá perfiles efectivos y orden de arranque.

<a id="aula09"></a>

## 09 · Registrar y reproducir

[Práctica 09](clases/09.md) · [Respuestas](soluciones.md#sol09) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Reproducir entradas y medir cambios de ritmo.

### 🧰 Antes de entrar al aula

PC A `make sim`. Aula B prepara carpeta única con mktemp según 09. Si falla, usá la traza de 0, 1 y 4 s del texto. La reproducción requiere dominio 71 local libre y solo observadores.

### 💬 Cómo empezar

«Ayer la tortuga se pasó. Si reproduzco los mensajes más despacio, ¿qué cambia?» Dejá que separen datos y reloj.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá los cuatro canales de 09. El grupo predice qué será continuo y qué aparecerá en ráfagas. |
| 30–75 | B graba con el bloque de 09. C cambia background_r y envía cuatro órdenes a 2 Hz con dos lectores. Tras 30 s cortá la grabación y cerrá simulador y emisores. B consulta `ros2 bag info "$sesion/datos"`. Verificá cuatro conteos positivos. |
| 75–90 | Contrastá carpeta padre y datos. En B y otra aula C configurá dominio 71 local como en 09. Comprobá que esté vacío antes de abrir hz en C. B reproduce normal y a 0.5, reiniciando hz. Sin consumidores de órdenes. |
| 90–120 | Pedí calcular una tasa con duración cero contemplada y explicar por qué reproducir el evento no configura otro nodo. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| Igual conteo, misma regularidad | ¿Qué indican las separaciones entre mensajes? | Los tiempos conservan las pausas. |
| El evento cambia el fondo | ¿Quién llamó al servicio de parámetros? | Una notificación documenta el cambio. |

### ⚠️ Dificultades frecuentes

**Calcula tantos intervalos como muestras.** Marcá las separaciones en papel. Pedí contrastar tamaño y conteos. A media velocidad se espera aproximadamente la mitad de Hz en una ventana suficiente.

### 🚦 Cuándo avanzar

Explica qué se mantuvo al variar la velocidad y aporta tamaños, duración y tasas. Si falta, separá tiempo grabado y tiempo de reproducción.

### 🔬 Comprobación

Con cuatro mensajes a 0, 1, 2 y 6 s, ¿qué tasa estimás entre el primero y el último?

### 🏁 Cierre

Ya sabemos cuándo. ¿En qué marco se midió la posición?

### 📝 Después de clase

Anotá los canales vacíos y cómo comprobaste el descubrimiento.

<a id="aula10"></a>

## 10 · Marcos y tiempo

[Práctica 10](clases/10.md) · [Respuestas](soluciones.md#sol10) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Invertir una transformación en el plano.

### 🧰 Antes de entrar al aula

Prepará [los ejes](figuras/marcos.svg) y dos aulas. Sin TF, girá papel transparente sobre el dibujo y verificá un punto de ida y vuelta.

### 💬 Cómo empezar

«El sensor está un metro adelante y mira a la izquierda. Desde él, ¿dónde queda la base?» Esperá que señalen un eje.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá el dibujo de 10. El grupo marca orígenes y predice la inversa con yaw π/2. |
| 30–75 | Aula A ejecuta el publicador estático de 10. En B alterná `ros2 run tf2_ros tf2_echo base_link sensor` y el orden inverso. Registrá Translation y yaw. Cerrá ambos y repetí con yaw cero. |
| 75–90 | Consultá sensor2. Ante Invalid frame persistente, contrastá el nombre con /tf_static usando la durabilidad de 10. |
| 90–120 | Pedí programar la inversa para cualquier ángulo y recuperar el punto original por composición. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| Cambio solo el signo | ¿La base y el sensor miran al mismo lado? | Primero hay que expresar el vector en los ejes correctos. |
| Usaría un dibujo a escala | ¿Qué par numérico debería devolver TF? | La construcción geométrica permite verificar la cuenta. |

### ⚠️ Dificultades frecuentes

**Solo niega la traslación.** ¿En qué ejes está escrita? Componé directa e inversa sobre un punto y exigí recuperar el original.

### 🚦 Cuándo avanzar

Obtiene (0,1) y (−1,0) en los respectivos ensayos. Si duda, poné yaw cero antes de girar la hoja.

### 🔬 Comprobación

Si el sensor gira mientras se toma una foto, ¿de qué instante pedirías la transformación?

### 🏁 Cierre

En vez de publicar cada unión a mano, ¿cómo describimos el montaje?

### 📝 Después de clase

Anotá el orden de los marcos y el signo que hubo que revisar.

<a id="aula11"></a>

## 11 · Del dibujo al modelo

[Práctica 11](clases/11.md) · [Respuestas](soluciones.md#sol11) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Vincular la unión del modelo con TF.

### 🧰 Antes de entrar al aula

Cerrá el publicador de 10. Aula A `cat /curso/03_modelo/modelo.xacro`. Identificá el joint. Si falta Xacro, compará el [modelo fijo](../curso/03_modelo/modelo.urdf) con el argumento del original.

### 💬 Cómo empezar

«Moví el cilindro y el sensor sigue en el mismo lugar según TF. ¿Puede pasar?» Esperá que señalen dos orígenes.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá visual y joint. El grupo predice el efecto de duplicar dx en el soporte. |
| 30–75 | Aula A genera un archivo único según 11 con dx:=0.20 y ejecuta robot_state_publisher. B consulta `ros2 run tf2_ros tf2_echo base_link sensor`. Registrá xyz. Cerrá ambos y repetí con 0.10. |
| 75–90 | Generá otro URDF con otro:=1. Compará origin y localizá el argumento que realmente usa el joint. |
| 90–120 | Pedí sumar yaw en una copia y comprobar π/2. Que defiendan qué información proporciona el árbol. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| Cambiaría el origen visual | ¿Qué relación padre e hijo se modificó? | Dibujo y marco se pueden desplazar por separado. |
| El XML ya cambió | ¿Qué archivo está usando el publicador vivo? | Hay que comprobar el modelo expandido y cargado. |

### ⚠️ Dificultades frecuentes

**Desplaza el visual con TF intacto.** Ubicá la unión padre e hijo. Verificá 0,10 m de diferencia horizontal y z constante.

### 🚦 Cuándo avanzar

Muestra cambio de 0,10 m en x y z constante. Si falta, compará ambos origin junto a la salida TF.

### 🔬 Comprobación

Si solo duplicás el radio del cilindro, ¿qué esperás de la traslación?

### 🏁 Cierre

Tenemos geometría. ¿Quién podría calcular una caída?

### 📝 Después de clase

Guardá el argumento usado y el valor leído.

<a id="aula12"></a>

## 12 · Ver y simular

[Práctica 12](clases/12.md) · [Respuestas](soluciones.md#sol12) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Distinguir visualización y simulación.

### 🧰 Antes de entrar al aula

Aula B `ign gazebo --versions` y `ros2 pkg prefix ros_gz_sim_demos`. Para la demo se espera Fortress 6. Si falta pantalla, usá el extracto de servidor de 12 e identificá lo que queda pendiente.

### 💬 Cómo empezar

«Vemos el robot en pantalla. ¿Qué evidencia tenemos de que alguien está calculando fuerzas?» Escuchá quién propone mirar la fuente.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá los dos recorridos de 12. El grupo separa descripción, transformaciones, física y puente. |
| 30–75 | Aula A `ros2 launch /curso/03_modelo/modelo.launch.py`. En RViz elegí base_link, TF y RobotModel según 12. En B configurá IGN_IP e IGN_PARTITION como indica la práctica y probá el servidor de 100 iteraciones. |
| 75–90 | Provocá la pérdida del marco con map y recuperá base_link. Cerrá A. En B lanzá diff_drive como en 12 y en C escuchá `ros2 topic echo /model/vehicle_blue/odometry --once`. Cerrá ventana y launch. |
| 90–120 | Cambiá el color en la copia del modelo con su launch. Pedí comparar TF y defender qué parte de cada recorrido quedó demostrada. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| La ventana prueba física | ¿Quién generó la odometría? | La vista representa datos ajenos. |
| Veo scene/info, entonces funciona el puente | ¿Qué mensaje recibió ROS? | Servidor disponible y recepción son pruebas distintas. |

### ⚠️ Dificultades frecuentes

**Atribuye la física a RViz.** Seguí el origen de la odometría. Pedí restaurar base_link o, sin pantalla, distinguir estado de escena de recepción ROS.

### 🚦 Cuándo avanzar

Identifica qué integra y qué dibuja, con evidencia del árbol y demo o límites de la traza. Si duda, separá ambos recorridos en el dibujo.

### 🔬 Comprobación

Llega odometría en odom y falta la transformación a map. ¿Qué puede funcionar todavía?

### 🏁 Cierre

Con una posición observable, ¿cómo comparamos dos maneras de llegar?

### 📝 Después de clase

Registrá versión, marco fijo y comprobaciones pendientes de pantalla.

<a id="aula13"></a>

## 13 · Control de posición sobre X

[Práctica 13](clases/13.md) · [Respuestas](soluciones.md#sol13) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Comparar dos controles desde el mismo origen.

### 🧰 Antes de entrar al aula

PC A `make sim`. Sin mando ni integrador, aula B `ros2 topic info /turtle1/cmd_vel -v` debe dar cero publicadores. Sin simulador, usá la [corrida de referencia](figuras/eje.png) y explicitá que pertenece a otro ensayo.

### 💬 Cómo empezar

«Le damos un 10 % más de tiempo. ¿De qué lado de la cinta termina?» Esperá una predicción con signo.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–35 | Dibujá x_ref − x con rumbo cero. El grupo predice errores para 3 y 3,3 s y qué pasa al saturar la orden. |
| 35–75 | Aula B `python3 /curso/control_x/comparar.py`. Mostrá la carpeta eje_ indicada. Que contrasten x y x_ref en la primera fila de cada CSV. El programa comprueba el rumbo al restablecer la pose, el CSV no incluye theta. |
| 75–100 | Lean las curvas y contrasten tiempo hasta parar, muestras, error final y máximo sobrepaso. En otra prueba cerrá A durante el avance para observar el aborto por falta de pose. |
| 100–120 | En la copia de 13 pedí repetir con 2 u, ajustar ambos tiempos y defender el efecto de duplicar Kp. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| El proporcional siempre gana | ¿Qué tolerancia admite y qué error dejó el reloj? | Una orden calibrada puede quedar más cerca. |
| Mayor ganancia duplica la rapidez | ¿Qué pasa al llegar a 2 u/s? | La saturación limita la comparación. |

### ⚠️ Dificultades frecuentes

**Compara distintas metas.** Revisá la primera fila de cada CSV. Contrastá sobrepaso y error con signo. En una corrida local, 3 s dio +0,008 u frente a +0,078 u con 2/s, compatible con parar dentro de tolerancia.

### 🚦 Cuándo avanzar

Justifica cuatro condiciones equivalentes salvo la variable ensayada. Si falta, alineá primera y última fila antes de mirar la gráfica.

### 🔬 Comprobación

Con meta 4 u, posición 4,3 y ganancia 2/s, ¿qué orden corresponde?

### 🏁 Cierre

Controlamos un eje. ¿Qué decisión nueva exige un punto fuera de esa recta?

### 📝 Después de clase

Anotá origen, meta y qué diferencia superó la variabilidad entre ensayos.

<a id="aula14"></a>

## 14 · Llegar y detectar fallos

[Práctica 14](clases/14.md) · [Respuestas](soluciones.md#sol14) · [Mapa](#mapadocente) · [Evaluación](evaluacion.md)

### 🎯 Qué queremos que descubran

Defender cuatro llegadas y una parada ante silencio.

### 🧰 Antes de entrar al aula

Solo simulación. PC A `make sim`, B `make monitor`. En aula C prepará la copia de 14. Esperá cero publicadores en cmd_vel y una ley local. Sin escritorio prepará la [consola del banco](../curso/05_integrador/README.md). Sin ROS, trabajá con la [curva medida](figuras/recorrido.png).

### 💬 Cómo empezar

«El archivo dice envío de cero. ¿Qué observación te falta para afirmar que alguien lo recibió?» Esperá que nombren otro proceso.

### ⏱️ Secuencia sugerida

| Minutos | Intervención, recurso y trabajo del grupo |
|--- | ---|
| 0–30 | Mostrá el grafo de 14. El grupo separa control y supervisor, anticipa los plazos y dibuja el giro corto. |
| 30–75 | C completa calcular en practicas/final. Verificá `python3 -c 'import ley; print(ley.__file__)'` y `python3 test_ley.py`. Tras reset, centro y publicadores verificados, C ejecuta `python3 control.py`. Comparen cuatro metas con PC D `make grafico` y el CSV. |
| 75–90 | Desde otro reset cortá A durante la marcha. Compará la salida de C y el cambio de B. Reabrí A tras tres segundos. El grupo identifica qué se recupera solo. |
| 90–120 | Con el escritorio detenido, usá el banco aislado del contrato en dominio 68, con la copia del estudiante. Pedí observar Twist y defender las curvas. Reservá las repeticiones para la práctica autónoma. |

### 🧠 Cómo conducir la conversación

| Si dicen… | Repregunta | Qué escuchar |
|--- | --- | ---|
| El supervisor frena | ¿Qué tópico de velocidad publica? | Informa estado y carece de autoridad sobre el mando. |
| El CSV alcanza | ¿Puede fallar la entrega después de publish? | Un observador confirma recepción, no reposo físico. |

### ⚠️ Dificultades frecuentes

**Afirma que el CSV demuestra frenado.** ¿Quién escucha Twist? Contrastá la ruta de la ley, la última muestra de cada una de las cuatro metas y el cero del observador.

### 🚦 Cuándo avanzar

Defiende giro, saturación, cuatro llegadas y cero externo ante corte. Si falta, aislá una falla en el banco antes de evaluar la trayectoria.

### 🔬 Comprobación

Tras el banco original, proponé otra primera meta. ¿Qué rumbo predecís antes de ejecutar?

### 🏁 Cierre

Volvé a los tres metros. ¿Qué evidencia pedirías en un robot físico antes de aceptar una llegada?

### 📝 Después de clase

Archivá referencias a pruebas, límite de cada evidencia y próximos ensayos, sin publicar datos individuales.
