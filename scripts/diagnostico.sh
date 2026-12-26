#!/usr/bin/env bash
set -u
cd "$(dirname "$0")/.." || exit 1
fallos=0
comprobar() {
    local nombre=$1 salida
    shift
    if salida=$("$@" 2>&1); then
        echo "[OK] $nombre"
    else
        echo "[ERROR] $nombre"
        [[ -z $salida ]] || echo "$salida" | tail -4
        ((fallos+=1))
    fi
}
dc=(docker compose -f compose.yaml)
aula=("${dc[@]}" exec -T -e ROS_DOMAIN_ID=25 -e ROS_LOCALHOST_ONLY=1 humble /ros_entrypoint.sh)
comprobar "Docker accesible" docker info
comprobar "Compose" docker compose version
comprobar "Pantalla y autorización X11" bash -c '[[ -n $DISPLAY && -n $(xauth nlist "$DISPLAY") ]]'
comprobar "Dispositivos DRM" bash -c 'ls /dev/dri/card[0-9]* && ls /dev/dri/renderD[0-9]*'
comprobar "Configuración local" "${dc[@]}" config -q
if ! "${dc[@]}" ps --status running --services 2>/dev/null | grep -qx humble; then
    echo '[ERROR] Servicio no disponible. Revisá los mensajes y ejecutá make iniciar.'
    exit 1
fi
echo '[OK] Servicio humble activo'
comprobar "GPU y OpenGL (ver make gpu)" bash scripts/gpu.sh
comprobar "Usuario del host sin root" "${aula[@]}" bash -c '[[ $EUID != 0 && $EUID == "$1" ]]' bash "$EUID"
comprobar "Curso de solo lectura" "${aula[@]}" bash -c '[[ ~/curso -ef /curso && -r ~/curso/04_supervision/monitor.py && ! -w /curso ]]'
comprobar "Workspace montado y escribible" "${aula[@]}" bash -c 'mountpoint -q ~/ros2_ws && test -w ~/ros2_ws/src'
comprobar "Humble, dominio 25 y comunicación local" "${aula[@]}" bash -c '[[ $ROS_DISTRO == humble && $ROS_DOMAIN_ID == 25 && $ROS_LOCALHOST_ONLY == 1 ]]'
comprobar "Python y rclpy" "${aula[@]}" python3 -c 'import rclpy, turtlesim.msg, geometry_msgs.msg'
comprobar "TurtleSim" "${aula[@]}" ros2 pkg prefix turtlesim
for programa in colcon rqt_graph; do
    comprobar "$programa" "${aula[@]}" which "$programa"
done
echo "Comprobaciones fallidas: $fallos"
exit "$fallos"
