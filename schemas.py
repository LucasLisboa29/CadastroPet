from pydantic import BaseModel, Field

class TutorEntrada(BaseModel):
    nome: str = Field(min_length=1)
    telefone: str | None = None

class TutorSaida(TutorEntrada):
    id: int 

class PetEntrada(BaseModel):
    nome: str = Field(min_length=1)
    especie: str = Field(min_length=1)
    raca: str | None = None
    idade: int = Field(ge=0)
    tutor_id: int

class PetSaida(BaseModel):
    id: int
    nome: str
    especie: str
    raca: str | None = None
    idade: int
    tutor_nome: str 

class PetEdicao(BaseModel):
    nome: str = Field(min_length=1)
    especie: str = Field(min_length=1)
    raca: str | None = None
    idade: int = Field(ge=0)
