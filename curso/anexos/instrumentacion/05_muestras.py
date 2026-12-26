"""Cada diccionario representa una medición. Agregá una cuarta y recalculá."""
muestras = [{"ms": 0, "rpm": 1400}, {"ms": 10, "rpm": 1500}, {"ms": 20, "rpm": 1600}]
total = 0
for muestra in muestras:
    total += muestra["rpm"]
print("Media en RPM:", total / len(muestras))
