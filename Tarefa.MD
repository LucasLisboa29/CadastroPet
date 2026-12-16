# Próxima tarefa: 3.4 Criar os modelos Pydantic de tutor e de pet (o que entra e o que sai)

# Para estar pronta, precisa:

# No projeto:
# criar um arquivo novo schemas.py, só com os modelos (nada de rota nem de banco nele).
# cada modelo é uma classe que herda de BaseModel (from pydantic import BaseModel), com os campos escritos com type hints.
# TutorEntrada: o que o cliente manda para cadastrar um tutor: nome (texto) e telefone (texto, opcional).
# TutorSaida: o que a API devolve: id + os mesmos campos do TutorEntrada.
# PetEntrada: o que o cliente manda para cadastrar ou editar um pet: nome, especie, idade e tutor_id.
# PetSaida: o que a API devolve: id, nome, especie, idade e o nome do tutor (igual ao que o buscarPets() já traz).
# regras de validação com Field (from pydantic import Field): nome do tutor, nome do pet e especie não podem ser texto vazio, e idade não pode ser negativa.
# não precisa mexer no api.py nem no database.py nesta tarefa: os modelos só vão ser usados nas rotas a partir da 3.5.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, abrir o Python interativo digitando python
# from schemas import TutorEntrada, PetEntrada
# TutorEntrada(nome="Ana", telefone="(34) 90000-0000"): cria sem erro
# TutorEntrada(nome="Ana"): cria sem erro (telefone é opcional)
# PetEntrada(nome="Rex", especie="Cachorro", idade=3, tutor_id=1): cria sem erro
# PetEntrada(nome="Rex", especie="Cachorro", idade="três", tutor_id=1): dá ValidationError
# PetEntrada(nome="Rex", especie="Cachorro", idade=-1, tutor_id=1): dá ValidationError
# PetEntrada(nome="", especie="Cachorro", idade=3, tutor_id=1): dá ValidationError
# sair do Python interativo com exit()
