from fastapi import FastAPI, HTTPException
from schemas import TutorEntrada, TutorSaida, PetEntrada, PetSaida, PetEdicao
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

@app.get("/pets", response_model=list[PetSaida])
def listar_pets():
    pets_banco = database.buscarPets()
    pets = []
    for pet in pets_banco:
        pets.append({"id": pet[0], "nome": pet[1], "especie": pet[2], "idade": pet[3], "tutor_nome": pet[4]})
    return pets

@app.post("/pets", response_model=PetSaida, status_code=201)
def criar_pet(pet: PetEntrada):
    tutor = database.buscarTutorPorId(pet.tutor_id)
    if tutor is None:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")
    pet_id = database.inserirPet(pet.nome, pet.especie, pet.idade, pet.tutor_id)
    return PetSaida(id=pet_id, nome=pet.nome, especie=pet.especie, idade=pet.idade, tutor_nome=tutor[1])

@app.get("/pets/{id}", response_model=PetSaida)
def buscar_pet_por_id(id: int):
    pet = database.buscarPetPorId(id)
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    return PetSaida(id=pet[0], nome=pet[1], especie=pet[2], idade=pet[3], tutor_nome=pet[4])

@app.put("/pets/{id}", response_model=PetSaida)
def editar_pet(id: int, pet: PetEdicao):
    pet_banco = database.buscarPetPorId(id)
    if pet_banco is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    database.atualizarPet(id, pet.nome, pet.especie, pet.idade)
    return PetSaida(id=id, nome=pet.nome, especie=pet.especie, idade=pet.idade, tutor_nome=pet_banco[4])

@app.delete("/pets/{id}", status_code=204)
def deletar_pet(id: int):
    pet_banco = database.buscarPetPorId(id)
    if pet_banco is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    database.removerPetBanco(id)