from fastapi import FastAPI, HTTPException, Depends
from schemas import TutorEntrada, TutorSaida, PetEntrada, PetSaida, PetEdicao
import database
from sqlalchemy.orm import Session
from conexao import get_db
from models import Tutor, Pet

app = FastAPI()
database.criarTabelas()

@app.get("/")
def raiz():
    return {"mensagem" : "API de pets no ar"}

@app.post("/tutores", response_model=TutorSaida, status_code=201)
def criar_tutor(tutor: TutorEntrada, db: Session = Depends(get_db)):
    novo_tutor = Tutor(nome=tutor.nome, telefone=tutor.telefone)
    db.add(novo_tutor)
    db.commit()
    return novo_tutor

@app.get("/tutores", response_model=list[TutorSaida])
def listar_tutores(db: Session = Depends(get_db)):
    return db.query(Tutor).all()

@app.get("/pets", response_model=list[PetSaida])
def listar_pets(db: Session=Depends(get_db)):
    pets_banco = db.query(Pet).all()
    pets = []
    for pet in pets_banco:
        pets.append(PetSaida(id=pet.id, nome=pet.nome, especie=pet.especie, idade=pet.idade, tutor_nome=pet.tutor.nome))
    return pets

@app.post("/pets", response_model=PetSaida, status_code=201)
def criar_pet(pet: PetEntrada, db: Session=Depends(get_db)):
    tutor = db.get(Tutor, pet.tutor_id)
    if tutor is None:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")
    novo_pet = Pet(nome=pet.nome, especie=pet.especie, idade=pet.idade, tutor_id=pet.tutor_id)
    db.add(novo_pet)
    db.commit()
    return PetSaida(id=novo_pet.id, nome=novo_pet.nome, especie=novo_pet.especie, idade=novo_pet.idade, tutor_nome=novo_pet.tutor.nome)
    
@app.get("/pets/{id}", response_model=PetSaida)
def buscar_pet_por_id(id: int, db: Session=Depends(get_db)):
    pet = db.get(Pet, id)
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    return PetSaida(id=pet.id, nome=pet.nome, especie=pet.especie, idade=pet.idade, tutor_nome=pet.tutor.nome)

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