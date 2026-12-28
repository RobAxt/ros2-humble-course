import yaml
from collections import defaultdict

with open("/tmp/inicio.txt") as archivo:
    inicio = int(archivo.read())

estadisticas = defaultdict(lambda: {
    "historicos": 0,
    "nuevos": 0
})

with open("/tmp/captura.yaml") as archivo:
    mensajes = list(yaml.safe_load_all(archivo))

print(f"{'Nodo':<15} {'Tiempo (s)':>12}  {'Tipo':<12} Mensaje")
print("-" * 75)

for msg in mensajes:
    if not msg:
        continue

    nodo = msg["name"]

    timestamp = (
        msg["stamp"]["sec"] * 10**9
        + msg["stamp"]["nanosec"]
    )

    delta = (timestamp - inicio) / 1e9

    if delta < 0:
        tipo = "Historico"
        estadisticas[nodo]["historicos"] += 1
    else:
        tipo = "Nuevo"
        estadisticas[nodo]["nuevos"] += 1

    print(f"{nodo:<15} {delta:>12.4f}  {tipo:<12} {msg['msg']}")

print("\nRESUMEN")
print("-" * 50)
print(f"{'Nodo':<15} {'Historicos':>10} {'Nuevos':>10} {'Total':>10}")

for nodo, datos in estadisticas.items():
    h = datos["historicos"]
    n = datos["nuevos"]

    print(f"{nodo:<15} {h:>10} {n:>10} {h+n:>10}")
