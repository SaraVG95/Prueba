from fondo import *

def main():
	path_in = input ("Introduce el nombre de la imagen que quieras cambiar: ")
	path_out = input ("Introduce el nombre de la imagen nueva que se va a crear: ")
	jpg_a_png(path_in, path_out)
	png_a_svg(path_in, path_out)

if __name__ == "__main__":
	main()