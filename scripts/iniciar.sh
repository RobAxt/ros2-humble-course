#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
fail() { echo "$*" >&2; exit 1; }
(( EUID != 0 )) || fail 'Ejecutá make sin sudo desde tu sesión gráfica.'
cards=(/dev/dri/card[0-9]*)
renders=(/dev/dri/renderD[0-9]*)
[[ -c ${cards[0]} && -c ${renders[0]} ]] || fail 'Faltan dispositivos DRM. Revisá ls -l /dev/dri en el host.'
# En equipos con varias GPU, buscar la tarjeta del primer nodo de render.
for card in "${cards[@]}"; do
    if [[ /sys/class/drm/${card##*/}/device -ef /sys/class/drm/${renders[0]##*/}/device ]]; then
        cards[0]=$card
        break
    fi
done
export HOST_UID="$EUID" HOST_GID VIDEO_GID RENDER_GID
HOST_GID=$(id -g)
VIDEO_GID=$(stat -c %g "${cards[0]}")
RENDER_GID=$(stat -c %g "${renders[0]}")
echo "Host $HOST_UID:$HOST_GID | ${cards[0]} GID $VIDEO_GID | ${renders[0]} GID $RENDER_GID"
# Actualizar solo las cuatro claves del proyecto y conservar otras opciones.
[[ ! -L .env && ( ! -e .env || -f .env ) ]] || fail 'Se esperaba un archivo regular en .env.'
tmp=$(mktemp .env.XXXXXXXX)
trap 'rm -f "$tmp"' EXIT
if [[ -f .env ]]; then
    sed -E '/^[[:space:]]*(export[[:space:]]+)?(HOST_UID|HOST_GID|VIDEO_GID|RENDER_GID)[[:space:]]*=/d' .env > "$tmp"
fi
printf 'HOST_UID=%s\nHOST_GID=%s\nVIDEO_GID=%s\nRENDER_GID=%s\n' \
    "$HOST_UID" "$HOST_GID" "$VIDEO_GID" "$RENDER_GID" >> "$tmp"
mv -fT "$tmp" .env
trap - EXIT
if [[ ${1:-} == --configurar ]]; then exit 0; fi
for cmd in docker xauth; do command -v "$cmd" >/dev/null || fail "Falta $cmd en el host."; done
[[ -n ${DISPLAY:-} ]] || fail 'Falta DISPLAY. Usá una terminal de tu sesión X11 o XWayland.'
[[ -d curso ]] || fail "Falta la carpeta curso junto a compose.yaml."
mkdir -p ros2_ws/src
[[ ! -d .xauth ]] || fail '.xauth es un directorio. Renombralo y reintentá.'
cookies=$(xauth nlist "$DISPLAY")
[[ -n $cookies ]] || fail 'No se encontró la cookie X11. Revisá DISPLAY y XAUTHORITY.'
tmp=$(mktemp .xauth.XXXXXXXX)
trap 'rm -f "$tmp"' EXIT
printf '%s\n' "$cookies" | sed 's/^..../ffff/' | xauth -f "$tmp" nmerge -
[[ -s $tmp ]] || fail 'No se pudo preparar la autorización gráfica.'
# Conservar el inode si el contenedor existente sigue usando este montaje.
umask 077
[[ ! -L .xauth ]] || fail "Enlace .xauth inesperado."
cat "$tmp" > .xauth
chmod 600 .xauth
dc=(docker compose -f compose.yaml)
"${dc[@]}" config -q
"${dc[@]}" up -d --build "$@" humble
"${dc[@]}" exec -T humble bash -ec '
  id
  ls -l /dev/dri
  for gid in "$1" "$2"; do [[ " $(id -G) " == *" $gid "* ]] || { echo "Falta GID $gid"; exit 1; }; done
  [[ -c $3 && -r $3 && -w $3 && -c $4 ]] || { echo "Revisá el acceso a $3 y la presencia de $4"; exit 1; }
' bash "$VIDEO_GID" "$RENDER_GID" "${renders[0]}" "${cards[0]}"
