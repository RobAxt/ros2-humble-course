"""Un paso recto. Cambiá el rumbo a pi y compará los signos."""
from math import cos, sin, pi


def desplazar(x, y, rumbo, distancia):
    return x + distancia * cos(rumbo), y + distancia * sin(rumbo)


print(desplazar(5, 5, pi / 2, 2))
