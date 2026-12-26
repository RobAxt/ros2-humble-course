"""Medí los instantes reales. Cambiá el período de 50 a 100 ms."""
import time

inicio = time.monotonic()
periodo = 0.05
for numero in range(1, 6):
    objetivo = inicio + numero * periodo
    time.sleep(max(0, objetivo - time.monotonic()))
    print(numero, round((time.monotonic() - inicio) * 1000, 2), "ms")
