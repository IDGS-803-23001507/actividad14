from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {
        "mensaje": "API ejecutándose en Docker",
        "version": "1.0"
    }

@app.get("/saludo")
def saludo():
    return {
        "mensaje": "Hola, API funcionando correctamente"
    }