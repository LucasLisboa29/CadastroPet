from fastapi import FastAPI
import database

app = FastAPI()
database.criarTabelas()

@app.get("/")
def raiz():
    return {"mensagem" : "API de pets no ar"}

