# Contrato del ensayo · Solo TurtleSim

[Volver a 14](../../docs/clases/14.md) · [Plantilla](../plantillas/ley.py) · [Referencia](ley.py) · [Adaptador ROS](control.py)

| Canal y tipo | Responsable | Escala y ritmo esperado |
|---|---|---|
| /turtle1/pose · turtlesim/msg/Pose | turtlesim → control_posicion y supervisor | x,y en u y theta en rad, alrededor de 60 Hz, medí con ros2 topic hz |
| /turtle1/cmd_vel · geometry_msgs/msg/Twist | control_posicion → turtlesim | linear.x en u/s y angular.z en rad/s, una por pose y cero al salir si el contexto sigue activo |
| /curso/error · std_msgs/msg/Float32 | control_posicion → observadores | distancia en u por pose válida |
| /curso/estado · std_msgs/msg/String | supervisor → observadores | 4 Hz, registra en consola solo las transiciones |

Cerrá mando y otros controladores. Con el simulador abierto verificá en el aula `ros2 topic info /turtle1/cmd_vel -v`. Debe haber cero publicadores y solo el simulador como receptor antes de empezar. Para la referencia en la PC abrí `make monitor`, `make integrador` y `make grafico` en terminales distintas. Para observar en vivo usá en otra aula `ros2 run rqt_plot rqt_plot /curso/error/data`.

## Decisiones

Las constantes de [ley.py](ley.py) mantienen las cuatro metas (7.5,5.5), (7.5,7.5), (5.5,7.5), (5.5,5.5) y la [ley proporcional de 13](../../docs/clases/13.md). Cada llegada a distancia ≤ 0,08 u genera cero y cambia de punto. La siguiente muestra puede mostrar un salto de error.

El reloj monotónico local mide recepción. Se aborta al alcanzar 5 s sin primera pose válida, 0,5 s desde la última válida o 60 s totales. El bucle revisa cada retorno de spin_once (espera hasta 0,1 s) y antes de actuar. No hay garantía de tiempo real. Una x, y o theta no finita ordena cero sin renovar el plazo. Una válida a tiempo permite continuar. Tras el vencimiento hay que reiniciar. Un dato repetido reciente puede ocultar una fuente congelada porque Pose no trae fecha de adquisición. La orden cero puede perderse y no acredita una parada física.

El supervisor mira solo x,y. Arranca SIN_DATOS, marca SIN_ACTUALIZACION desde 2 s de silencio y se recupera al volver a recibir. Con muestra reciente distingue INVALIDA, BORDE y NORMAL en ventana didáctica de 11 u. El parámetro margen vale 1,0 u, admite desde 0 hasta menos de 5,5 y fuera de rango genera CONFIG_INVALIDA. Probá `ros2 param set /supervisor margen 0.5`. No emite velocidad.

## Datos y repetición

Cada ejecución crea un CSV único en ~/ros2_ws. Cada fila válida lleva s (segundos desde inicio), punto (1 a 4), x, y, objetivo_x, objetivo_y y error (u), v (u/s) y w (rad/s). La parada por silencio no tiene muestra asociada. Observá la orden por separado. Copiá la ruta impresa después de Registro en la variable de esta terminal 🐳

```bash
read -r archivo
```

Pegá la ruta y pulsá Enter. Después ejecutá

```bash
python3 /curso/05_integrador/graficar.py "$archivo"
```

Abrí el PNG nuevo desde ros2_ws en la PC. Contrastá trayectoria y metas activas con error por tiempo. Un CSV sin muestras solo tiene encabezado.

Para repetir el banco de referencia en 🖥️ PC usá `make consola`. Dentro de esa consola sin red externa, sin otros nodos, ejecutá

```bash
export ROS_DOMAIN_ID=68
ros2 daemon stop || true
python3 /curso/05_integrador/ensayo.py
```

El banco usa poses sintéticas para inicio sin datos, corte durante avance y NaN con recuperación seguida de corte. Luego lanza TurtleSim sin ventana para el recorrido completo. Verifica el último Twist cero en cada caso y las cuatro llegadas en el CSV nominal. Para probar tu versión copiá ensayo.py junto a tu control.py y ley.py y ejecutá esa copia. Cerrá con exit y el comando de [consola](../../README.md).
