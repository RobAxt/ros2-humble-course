"""Modelo unidimensional. Posición en u y tiempo en segundos."""
from math import isfinite


def velocidad(error, kp):
    if not isfinite(error) or not isfinite(kp) or kp <= 0:
        raise ValueError("Se requieren error finito y ganancia positiva finita")
    if abs(error) <= 0.08:
        return 0.0
    return max(-2.0, min(2.0, kp * error))


def revisar(ahora, ultima, inicio):
    if ahora - ultima >= .5:
        raise TimeoutError("Sin pose reciente")
    if ahora - inicio >= 15:
        raise TimeoutError("Límite de ensayo")
