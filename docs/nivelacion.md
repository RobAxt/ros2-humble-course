# 🟢 ¿Qué conviene repasar?

Podés empezar por [00](clases/00.md) sin instalar nada. Para esa clase alcanza con interpretar distancia, velocidad y tiempo. Si querés repasar unidades, convertí 10 cm a metros y 200 ms a segundos antes de desplegar la clave.

<details>
<summary>Ver conversiones</summary>

Dividí por 100 para pasar de centímetros a metros y por 1.000 para pasar de milisegundos a segundos. Obtenés 0,10 m y 0,2 s. Multiplicá m/s por s y verificá que queden metros.

</details>
En 01 vas a empezar ejecutando ejemplos provistos. Para entender y escribir `mi_entorno.py` al final de esa clase necesitás variables, llamadas, `if` y `print`. En 02 vas a modificar una función existente.


Las cuatro preguntas siguientes preparan las prácticas posteriores. Respondé antes de leer las claves.

1. ¿Cómo ubicás la carpeta actual y revisás cambios sin publicarlos?
2. ¿Qué queda si se reemplaza el contenedor?
3. ¿Por qué dos instancias de Motor pueden mostrar velocidades distintas?
4. ¿Cómo controlás una entrada inválida y medís el tiempo transcurrido?

## Claves y práctica selectiva

1. 🖥️ Desde el clon usá `pwd`, `ls`, `cd docs`, `cd ..`, `git status --short` y `git diff`. Git compara versiones y status también lista archivos nuevos.
2. El montaje de ros2_ws vive en la PC. La imagen es la base reproducible del contenedor. Repetí [01](clases/01.md) y consultá [Docker](entorno.md).
3. Cada objeto tiene su propio estado en self. En la PC probá `python3 curso/anexos/instrumentacion/06_motor.py`. Revisá los [diez ejercicios](../curso/anexos/instrumentacion/README.md) para practicar variables, listas y clases.
4. Capturá la excepción específica y usá diferencias de reloj monotónico. Guardá este contenido en un archivo nuevo ros2_ws/reloj.py

```python
from time import monotonic
inicio = monotonic()
try:
    print(float(input("Velocidad en u/s: ")))
except ValueError:
    print("Ingresá un número con punto decimal")
print(monotonic() - inicio, "s")
```

En la PC ejecutá `python3 ros2_ws/reloj.py` dos veces, con texto y con 1.5. Explicá por qué incluye el tiempo de escritura.
