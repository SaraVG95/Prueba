'''
En este primer programa, vamos a
practicar la sintáxis básica de Python

'''

# Esto "imprime hola" mundo en pantalla:
print("hola mundo")

edad = 25
precio = 19.90
nombre = "Python"

print("edad",type(edad),"precio",(type(precio)))

lista1 = [1, 2, 3, 4]
print(lista1[1])

midiccionario = {
	"nombre":"Paquito",
	"apellido":"Chocolatero",
	"usuario":"chocopaquito",
	"contraseña":"1234"
}

print(midiccionario["nombre"])

conjunto2 = {1,2,3,"hola","adios"}

print(list(conjunto2)[2])

numero1 = input("Introduce un número:","")
print(numero1)