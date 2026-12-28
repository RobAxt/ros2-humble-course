# 01 · ¿Qué entorno recibió tu programa?

**Práctica fundamental** de la [Clase 01](../../../docs/clases/01.md). Acabás de abrir otra terminal. Antes de repetir toda la instalación, podemos pedirle al programa una pista sobre dónde está corriendo.

En 🖥️ la PC, desde la raíz del proyecto, entrá con `make aula` una vez iniciado el servicio. En 🐳 el contenedor probá las dos ejecuciones de [entorno.py](entorno.py).

```bash
cd ~/ros2_ws/practicas/01
python3 entorno.py
env -u ROS_DISTRO python3 entorno.py
```

En el aula esperamos leer `humble`. La segunda vez le quitamos `ROS_DISTRO` solo al proceso que acabamos de lanzar. El programa consulta la variable con `os.getenv` y muestra `Falta ROS_DISTRO` si está ausente o vacía. Al repetir el primer comando deberías volver a ver `humble`.

Entre las dos lecturas Python sigue instalado. Incluso podría cargar `rclpy` en ambas. Lo que acabás de observar es la configuración que heredó el proceso. Para probar la biblioteca, volvé al experimento de importación de la clase.

La PC ve esta misma carpeta en `ros2_ws/practicas/01`. Si querés probar otra respuesta, guardala como `mi_entorno.py` junto a la referencia. Esa copia queda fuera de Git.
