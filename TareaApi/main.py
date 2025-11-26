from fastapi import FastAPI
from fastapi.responses import StreamingResponse
app = FastAPI()

@app.get("/api1")
def hello(name = None):
    if name is None:
        text = 'Hello!'
    else:
        text = 'Hello ' + name + '!'
    return text

@app.get("/get-iris")
def get_iris():

    import pandas as pd
    url ='https://gist.githubusercontent.com/curran/a08a1080b88344b0c8a7/raw/0e7a9b0a5d22642a06d3d5b9bcbad9890c8ee534/iris.csv'
    iris = pd.read_csv(url)

    return iris

@app.get("/plot-iris")
def plot_iris():

    import pandas as pd
    import matplotlib.pyplot as plt

    url ='https://gist.githubusercontent.com/curran/a08a1080b88344b0c8a7/raw/0e7a9b0a5d22642a06d3d5b9bcbad9890c8ee534/iris.csv'
    iris = pd.read_csv(url)

    plt.scatter(iris['sepal_length'], iris['sepal_width'])
    plt.savefig('iris.png')
    file = open('iris.png', mode="rb")

    return StreamingResponse(file, media_type="image/png")

# Si ponemos en el navegador http://127.0.0.1:8000/api1 tendremos nuestra api (igual que /get-iris o /plot-iris), pero si en vez de /api1
# ponemos /docs podremos ver la documentación automática de nuestra api generada por FastAPI
# y si ponemos /redoc veremos otra versión de la documentación automática.