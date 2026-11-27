from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {
        "mensaje": "API actualizada y ejecutándose en Docker",
        "version": "2.0"
    }

@app.get("/saludo")
def saludo():
    return {
        "mensaje": "Hola, esta es la segunda API funcionando correctamente"
    }