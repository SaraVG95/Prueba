# NIVEL 1 — Fundamentos básicos

# # 1.Variables y entrada de usuario

# # Pide al usuario su nombre y edad, y muestra un mensaje como:
# # print(f"Hola {nombre}, el año que viene tendrás {edad + 1} años.")
# nombre = input("Dime tu nombre: ");
# edad = int(input("Dime tu edad: "));
# print(f"Hola {nombre}, tienes {edad} años");
# print(f"Hola {nombre}, el año que viene tendrás {edad + 1} años.")


# # 2.Condicionales

# # Pide una nota del 0 al 10 y muestra:
# # “Suspenso” si es < 5
# # “Aprobado” si es 5–6
# # “Notable” si es 7–8
# # “Sobresaliente” si es 9–10

# nota = int(input("Dime tu nota: "));
# if (nota < 5):print("Suspenso");
# if(nota == 5 or nota == 6):print("Aprobado");
# if(nota == 7 or nota == 8):print("Notable");
# if(nota == 9 or nota == 10):print("Sobresaliente");


# # 3.Bucles

# # Escribe un programa que pida un número n y muestre todos los números del 1 al n.
# n=int(input("Dime un numero: "));
# for i in range(5, n):print(i);


# # 4.Listas

# # Pide 5 números y guárdalos en una lista. Luego muestra:
# # El mayor y el menor
# # La suma de todos
# # El promedio

# lista=[];
# for i in range(5):
# 	numero=int(input("Dime un numero: "));
# 	lista.append(numero);
# print(max(lista));
# print(min(lista));
# print(sum(lista));
# print(sum(lista)/(len(lista)));



# NIVEL 2 — Funciones y estructuras

# # 1.Funciones simples

# # Crea una función es_par(numero) que devuelva True si el número es par, False si no.
# # Pide un número al usuario y usa esa función para decir si es par o impar.
# numero=int(input("Dime un numero: "));
# def es_par(numero):
# 	if(numero%2 == 0):return True;
# 	else:return False;
# if(es_par(numero)):
# 	print(f"El numero {numero} es par");
# else:print(f"El numero {numero} es impar");

# 2.Funciones con listas

# Crea una función promedio(lista) que devuelva el promedio de una lista de números.


# 3.Juego simple: Adivina el número

# El ordenador genera un número entre 1 y 10.
# El usuario tiene que adivinarlo, y el programa le dice si su intento es mayor o menor.


# NIVEL 3 — Listas, aleatorios y validaciones

# Lista aleatoria

# Crea una lista con 5 números aleatorios entre 1 y 10.

# Pide un número al usuario y di si está o no en la lista.

# Simulación simple

# Simula el lanzamiento de un dado 100 veces y muestra:

# Cuántas veces salió cada número (1–6).

# Validación de entrada

# Pide al usuario una letra entre A, B, C o D.

# Si introduce otra cosa, vuelve a preguntar hasta que lo haga bien.