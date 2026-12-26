"""Estado de una medición. El reloj y la última recepción se expresan en segundos."""
import math


def evaluar(ahora, ultima, x, y, margen=1.0, plazo=2.0):
    if ultima is None:
        return 'SIN_DATOS'
    if ahora - ultima >= plazo:
        return 'SIN_ACTUALIZACION'
    if not (math.isfinite(x) and math.isfinite(y)):
        return 'INVALIDA'
    # Ventana didáctica de 11 x 11, independiente del límite exacto de TurtleSim.
    if min(x, y, 11.0 - x, 11.0 - y) <= margen:
        return 'BORDE'
    return 'NORMAL'
