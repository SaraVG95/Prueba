# Ejercicio 8: Argumentos desde la línea de comandos

import sys

def main():
    # sys.argv es una lista con los argumentos de la línea de comandos
    # El primer elemento (posición 0) es siempre el nombre del archivo
    print("Argumentos recibidos:", sys.argv)

    # Si hay argumentos adicionales, los mostramos
    if len(sys.argv) > 1:
        nombre = sys.argv[1]
        print(f"Hola, {nombre} 👋")
    else:
        print("No se proporcionó ningún argumento")

if __name__ == "__main__":
    main()
    

#Ejecución desde consola:

#Caso sin argumentos:
#python main.py
#Salida esperada:
#Argumentos recibidos: ['main.py']
#No se proporcionó ningún argumento

# Caso con argumento:
#python main.py Ana
#Salida esperada:
#Argumentos recibidos: ['main.py', 'Ana']
#Hola, Ana 👋


# Extension (con edad y ciudad):

def main():
	print("Argumentos recibidos:", sys.argv)

	if len(sys.argv) > 1:
		if len(sys.argv) >= 4:
			nombre = sys.argv[1]
			try:
				edad = int(sys.argv[2])
			except ValueError:
				print("Por favor, introduce un número entero para la edad en el segundo parametro.")
				return
			ciudad = sys.argv[3]
			print(f"Hola {nombre}, tienes {edad} años y vives en {ciudad}")