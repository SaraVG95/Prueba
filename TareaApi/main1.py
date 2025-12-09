from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import pandas as pd
import matplotlib.pyplot as plt
from pydantic import BaseModel

# La llamaremos "iesazarquiel"
app = FastAPI(title="iesazarquiel")

# --------------- Apuntes explicativos -----------------
@app.get("/api1")
def hello(name = None):
    if name is None:
        text = 'Hello!'
    else:
        text = 'Hello ' + name + '!'
    return text

@app.get("/get-iris")
def get_iris():

    url ='https://gist.githubusercontent.com/curran/a08a1080b88344b0c8a7/raw/0e7a9b0a5d22642a06d3d5b9bcbad9890c8ee534/iris.csv'
    iris = pd.read_csv(url)

    return iris

@app.get("/plot-iris")
def plot_iris():

    url ='https://gist.githubusercontent.com/curran/a08a1080b88344b0c8a7/raw/0e7a9b0a5d22642a06d3d5b9bcbad9890c8ee534/iris.csv'
    iris = pd.read_csv(url)

    plt.scatter(iris['sepal_length'], iris['sepal_width'])
    plt.savefig('iris.png')
    file = open('iris.png', mode="rb")

    return StreamingResponse(file, media_type="image/png")

# --------------- Apuntes explicativos -----------------

# --------------- Actividad 1 -----------------

# Si ponemos en el navegador http://127.0.0.1:8000/api1 tendremos nuestra api (igual que /get-iris o /plot-iris), pero si en vez de /api1
# ponemos /docs podremos ver la documentación automática de nuestra api generada por FastAPI
# y si ponemos /redoc veremos otra versión de la documentación automática.

# Ejercicio Api: 
# - Obtendrá los datos del CSV adjunto.
df = pd.read_csv("datos_alumnos.csv", sep=";", encoding="latin-1")

# - Tenga tres endpoints llamados: info-alumnos, asistencia, notas (a los que se podrán realizar solicitudes GET)
# - El endpoint info-alumnos no recibe ningún parámetro. Y devolverá el listado de IDs de alumnos a consultar.
@app.get("/info-alumnos")
def info():
    ids = df["ID"].tolist()
    return {"ids": ids}

# - El endpoint asistencia recibe un parámetro opcional, que será el ID del alumno.
# Y devolverá el nombre y apellidos de ese alumno y su % de asistencia
@app.get("/asistencia")
def asistencia(id: int | None = None):
    if id is None:
        return {
            "modo": "Este endpoint recibe un parámetro opcional llamado id",
            "posibles_ids": df["ID"].tolist()
        }

    fila = df[df["ID"] == id]

    if fila.empty:
        return {"error": "ID no encontrado"}

    fila = fila.iloc[0]
    return {
        "id": id,
        "nombre": fila["Nombre"],
        "apellidos": fila["Apellidos"],
        "asistencia_pct": fila["Asistencia"]
    }

# - El endpoint notas recibirá dos parámetros opcionales: ID del alumno y nota consultada.
# Y devolverá el nombre y apellidos del alumno y su calificación en esa categoría.
@app.get("/notas")
def notas(id: int | None = None, nota: str | None = None):
    columnas_notas = ["Nota1", "Nota2", "Nota3"]

    if id is None or nota is None:
        return {
            "modo": "Este endpoint recibe dos parámetros opcionales: id y nota",
            "posibles_ids": df["ID"].tolist(),
            "posibles_notas": columnas_notas
        }

    fila = df[df["ID"] == id]

    if fila.empty:
        return {"error": "ID no encontrado"}

    if nota not in columnas_notas:
        return {"error": "La nota indicada no existe"}

    fila = fila.iloc[0]
    return {
        "id": id,
        "nombre": fila["Nombre"],
        "apellidos": fila["Apellidos"],
        "categoria": nota,
        "calificacion": fila[nota]
    }

# - Para los dos últimos endpoints, en caso de que no se especifique ningún parámetro,
# se debe mostrar un mensaje informando del modo del numero de parámetros que recibe y
# los posibles valores que se le pueden indicar a dicho endpoint.

# --------------- Actividad 1 -----------------