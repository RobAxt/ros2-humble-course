"""Importá una función de otro archivo. Probá referencias de 900 y 2000 RPM."""
from regulador import proporcional

referencia = 1500
medicion = 1200
print("Corrección en %:", proporcional(referencia - medicion, 0.2, 100))
