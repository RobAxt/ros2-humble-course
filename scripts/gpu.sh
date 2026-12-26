#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dc=(docker compose -f compose.yaml)
cid=$("${dc[@]}" ps -q humble)
[[ -n $cid ]] || { echo 'Ejecutá make iniciar.'; exit 1; }
docker inspect --format 'Devices={{json .HostConfig.Devices}} Groups={{json .HostConfig.GroupAdd}}' "$cid"
"${dc[@]}" exec -T humble sh -ec 'id; ls -l /dev/dri; command -v glxinfo'
info=$("${dc[@]}" exec -T humble glxinfo -B)
echo "$info"
if grep -Eiq 'llvmpipe|softpipe|swrast|software rasterizer|Accelerated: no|direct rendering: No' <<< "$info"; then
    echo 'Renderizado por software o indirecto. Revisá los permisos y la sesión gráfica.' >&2
    exit 1
fi
grep -qi 'OpenGL renderer string:' <<< "$info" || { echo 'No se identificó el renderer.'; exit 1; }
