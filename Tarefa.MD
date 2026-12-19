# Próxima tarefa: 3.6 POST /pets e GET /pets (com o nome do tutor)

# Para estar pronta, precisa:

# No projeto:
# no api.py, importar os modelos PetEntrada e PetSaida do schemas.py.
# GET /pets: busca com o buscarPets() e devolve a lista de pets, cada um no formato PetSaida (id, nome, especie, idade e tutor_nome).
# POST /pets: recebe um PetEntrada no corpo da requisição, salva com o inserirPet() do database.py e devolve o pet criado (com o id e o nome do tutor) no formato PetSaida.
# o POST /pets responde com status 201 (Created).
# as duas rotas declaram o formato da resposta com response_model.
# para descobrir o nome do tutor no POST, criar no database.py uma função buscarTutorPorId(id), com SELECT ... WHERE id = ?, que devolve a linha do tutor (ou None se não existir).
# não mexer no SQL das funções que já existem no database.py.
# fica para a 3.7: responder 404 quando o tutor_id não existir.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, ligar o servidor com o uvicorn
# abrir http://127.0.0.1:8000/docs no navegador
# GET /tutores para ver o id de um tutor que existe
# POST /pets com {"nome": "Rex", "especie": "cachorro", "idade": 3, "tutor_id": <id de um tutor>}: volta 201 e o pet com id e tutor_nome
# POST /pets com {"nome": "Mia", "especie": "gato", "idade": -1, "tutor_id": <id de um tutor>}: volta 422
# POST /pets com {"nome": "Mia", "especie": "gato"}: volta 422 (faltam campos)
# GET /pets: volta 200 e a lista de pets, cada um com o nome do tutor
# desligar o servidor (Ctrl + C), ligar de novo e o GET /pets continua mostrando os mesmos pets
