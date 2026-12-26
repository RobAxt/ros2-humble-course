"""Reproducí el segundo experimento cambiando x y velocidad."""
x = 5.544444
velocidad = 1.0
periodo = 0.016
for ciclo in range(63):
    x = x + velocidad * periodo
print("Posición final:", round(x, 6))
