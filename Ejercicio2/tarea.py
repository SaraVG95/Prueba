import sys

'''
Definir variable para numero
Pedir usuario introdzca un numero
Validar que el usuario solo introduce valor del 1-10
Imprimir el numero multiplicado por un rango del 1-10 y el resultado
'''

global num_usuario

def pintar_tablas(numero):
	for i in range (1, 11):
		print(f"{numero} x {i} = {numero * (i)  }")

def pedir_numero():
	global num_usuario
	while num_usuario < 1 or num_usuario > 10:
		try:
			num_usuario = int(input("Que tabla de multiplicar quieres?:"))
		except ValueError:
			print("Introduce valores del 1-10")
		except:
			print("Ha ocurrido un error")

def ejecutar_con_argumento():
	if len(sys.argv)<1 and len(sys.argv)>1:
		print("El programa solo recibe un argumento")
	else:
		pintar_tablas(int(sys.argv[1]))