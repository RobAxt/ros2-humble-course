from math import atan2, sin, cos, hypot, isfinite

PUNTOS = [(7.5, 5.5), (7.5, 7.5), (5.5, 7.5), (5.5, 5.5)]
TOLERANCIA = 0.08


def calcular(pose, objetivo):
    if not all(map(isfinite, (pose.x, pose.y, pose.theta, *objetivo))):
        return None, 0.0, 0.0, None
    # TODO: calculá la distancia, el error angular y las dos velocidades.
    # Retorná (distancia_u, v_u_s, w_rad_s, error_angular_rad).
    # Distancia cero: ángulo indefinido (None). Dentro de tolerancia: v=w=0.
    raise NotImplementedError("Completá calcular antes del ensayo")


def vencimiento(ahora, inicio, ultima):
    if ultima is None and ahora - inicio >= 5:
        return "Sin posición. Iniciá make sim primero."
    if ultima is not None and ahora - ultima >= 0.5:
        return "Se interrumpió la recepción de posiciones válidas."
    if ahora - inicio >= 60:
        return "Tiempo máximo de recorrido superado."
    return None
