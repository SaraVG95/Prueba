# Juego Mastermind

import random
import emoji

COLORES = ["R", "V", "B", "N"]
LONGITUD = 4
INTENTOS = 0

print(emoji.emojize("¡Bienvenido al juego Mastermind!"))
print("Tienes que adivinar el código de 4 colores")
print("Los colores posibles son: R (Rojo), V (Verde), B (Blanco), N (Negro)")

codigo = [random.choice(COLORES) for _ in range(LONGITUD)]

while True:
    jugada = input("Introduce tu combinación: ").strip().upper().trim()
    if len(jugada) != LONGITUD:
        print("Entrada no válida. Usa 4 letras entre R, V, B, N.")
        continue

    INTENTOS += 1
    intento = list(jugada)

    # Contar aciertos exactos (color + posición)
    aciertos_posicion = 0
    for i in range(LONGITUD):
        if intento[i] == codigo[i]:
            aciertos_posicion += 1

    # Contar aciertos de color (aunque estén en otra posición)
    aciertos_color = 0
    for color in COLORES:
        aciertos_color += min(codigo.count(color), intento.count(color))


    if aciertos_posicion == LONGITUD:
        print(f"¡Enhorabuena! Has acertado en {INTENTOS} intentos")
        break
    else:
        print(f"Has acertado {aciertos_color} colores en total")
        print(f"De ellos, {aciertos_posicion} están en la posición correcta")
