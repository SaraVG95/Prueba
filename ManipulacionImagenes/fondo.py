from PIL import Image
from rembg import remove
import aspose.words as aw

# funcion
def jpg_a_png (path_in, path_out):
	path_input = f"./img/{path_in}.jpg"
	path_output = f"./img/{path_out}.png"
	#Abrimos la imagen y la asignamos a una variable
	foto = Image.open (path_input)
	#Aplicamos la funcion para eliminar el fondo y guardamos el resultado en la ruta de salida
	salida=remove(foto)
	salida.save(path_output)


def png_a_svg(path_in, path_out):
	doc = aw.Document()
	builder = aw.DocumentBuilder(doc)

	shape = builder.insert_image(f"./img/{path_in}.png")
	shape.get_shape_renderer().save(f"./img/{path_out}.svg", aw.saving.ImageSaveOptions(aw.SaveFormat.SVG))