"""Reemplazá la muestra inválida. ¿Qué diferencia hay entre cero y sin dato?"""
for dato in ["1500", "sin señal", "0"]:
    try:
        rpm = int(dato)
        print("RPM:", rpm)
    except ValueError:
        print("Muestra inválida:", dato)
