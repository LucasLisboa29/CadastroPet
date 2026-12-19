from fastapi import FastAPI
from schemas import TutorEntrada, TutorSaida
import database

app = FastAPI()
database.criarTabelas()

@app.get("/")
def raiz():
    return {"mensagem" : "API de pets no ar"}

@app.post("/tutores", response_model=TutorSaida, status_code=201)
def criar_tutor(tutor: TutorEntrada):
    tutor_id = database.inserirTutor(tutor.nome, tutor.telefone)
    return TutorSaida(id=tutor_id, nome=tutor.nome, telefone=tutor.telefone)

@app.get("/tutores", response_model=list[TutorSaida])
def listar_tutores():
    tutores_banco = database.buscarTutores()
    tutores=[]
    for tutor in tutores_banco:
        tutores.append({"id": tutor[0], "nome": tutor[1], "telefone": tutor[2]})
    return tutores