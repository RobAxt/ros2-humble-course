from math import atan2, sin, cos, hypot, isfinite

PUNTOS = [(7.5, 5.5), (7.5, 7.5), (5.5, 7.5), (5.5, 5.5)]
TOLERANCIA = 0.08


def calcular(pose, objetivo):
    if not all(map(isfinite, (pose.x, pose.y, pose.theta, *objetivo))):
        return None, 0.0, 0.0, None
    dx = objetivo[0] - pose.x
    dy = objetivo[1] - pose.y
    distancia = hypot(dx, dy)
    angulo = atan2(dy, dx) - pose.theta
    error = atan2(sin(angulo), cos(angulo))  # Giro más corto.
    v = w = 0.0
    if distancia > TOLERANCIA:
        w = max(-3.0, min(3.0, 4 * error))
        if abs(error) < 0.2:
            v = min(2.0, 2 * distancia)
    return distancia, v, w, error if distancia else None


def vencimiento(ahora, inicio, ultima):
    if ultima is None and ahora - inicio >= 5:
        return "Sin posición. Iniciá make sim primero."
    if ultima is not None and ahora - ultima >= 0.5:
        return "Se interrumpió la recepción de posiciones válidas."
    if ahora - inicio >= 60:
        return "Tiempo máximo de recorrido superado."
    return None
