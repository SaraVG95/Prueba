# Ejercicio 1: Tipos de datos y entrada de usuario

nombre = input("¿Cuál es tu nombre? ")
edad = int(input("¿Cuál es tu edad? "))
altura = float(input("¿Cuál es tu altura en metros? "))

print(f"Hola {nombre}, tienes {edad} años y mides {altura} metros.")

print("Tipo de 'nombre':", type(nombre))
print("Tipo de 'edad':", type(edad))
print("Tipo de 'altura':", type(altura))


# Ejercicio 2: Funciones básicas

peso = float(input("¿Cuál es tu peso en kg? "))

def saludar(nombre):
    return f"Hola {nombre}"

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

print(saludar(nombre))
imc = calcular_imc(peso, altura)
print(f"Tu IMC es {imc:.2f}")


# Ejercicio 3: Parámetros con valores por defecto y *args

def presentar_persona(nombre="Usuario", edad=None, *aficiones):
    mensaje = f"{nombre} tiene {edad} años"
    if aficiones:
        mensaje += " y le gusta: " + ", ".join(aficiones)
    print(mensaje)

# Pruebas
presentar_persona("Ana", 25, "leer", "correr", "viajar")
presentar_persona("Pedro")
presentar_persona()


# Ejercicio 4: Manejo de errores

nombre = input("¿Cuál es tu nombre? ")
edad = int(input("¿Cuál es tu edad? "))
altura = float(input("¿Cuál es tu altura en metros? "))

while True:
    try:
        edad = int(input("Introduce tu edad: "))
        break
    except ValueError:
        print("Error: ingresa un número entero.")

while True:
    try:
        altura = float(input("Introduce tu altura en metros: "))
        break
    except ValueError:
        print("Error: ingresa un número decimal (usa punto).")



# Ejercicio 5: Libreria externa

import emoji

print(emoji.emojize("¡Bienvenido! :smile:", language="alias"))

def calcular_imc_con_emoji(peso, altura):
    imc = peso / (altura ** 2)
    if imc < 18.5:
        estado = "Bajo peso " + emoji.emojize(":warning:", language="alias")
    elif imc < 25:
        estado = "Normal " + emoji.emojize(":smile:", language="alias")
    else:
        estado = "Sobrepeso " + emoji.emojize(":exclamation:", language="alias")
    return imc, estado

imc, estado = calcular_imc_con_emoji(peso, altura)
print(f"Tu IMC es {imc:.2f} -> {estado}")


# Ejercicio 6: Entorno virtual y requirements

# En consola haremos todo esto:
# Crear entorno virtual:
# python -m venv env
# Activar entorno:
# .\env\Scripts\activate
# Instalar librería
# pip install emoji
# Guardar en requirements
# pip freeze > requirements.txt



# Ejercicio 7:

entrada = input("Introduce una lista de números separados por comas: ")
numeros = [int(n) for n in entrada.split(",")]

suma = sum(numeros)
promedio = suma / len(numeros)
maximo = max(numeros)
minimo = min(numeros)

print(f"La suma es {suma}, el promedio es {promedio}, el máximo es {maximo} y el mínimo es {minimo}")

