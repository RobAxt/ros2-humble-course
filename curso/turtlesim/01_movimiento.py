"""Construí una orden y mirá sus campos. Todavía no hay transmisión."""
from geometry_msgs.msg import Twist

velocidad = 1.0
giro = 0.0
mensaje = Twist()
mensaje.linear.x = velocidad
mensaje.angular.z = giro

print(mensaje)
