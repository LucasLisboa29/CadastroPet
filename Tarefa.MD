# Próxima tarefa: 4.5 Migrar POST /pets, GET /pets e GET /pets/{id}

# Para estar pronta, precisa:

# No api.py, nos imports:
# importar também o Pet, que vem de models.py.

# No GET /pets:
# receber a session como parâmetro, usando Depends com o get_db.
# buscar todos os pets pela session, sem usar o database.py.
# retornar a lista com id, nome, especie, idade e tutor_nome.
# pegar o nome do tutor pelo relacionamento (pet.tutor), sem escrever JOIN.

# No GET /pets/{id}:
# receber a session do mesmo jeito.
# buscar o pet pelo id com o db.get.
# se o pet não existir, continuar devolvendo 404 "Pet não encontrado".

# No POST /pets:
# receber a session do mesmo jeito.
# buscar o tutor pelo tutor_id com o db.get.
# se o tutor não existir, continuar devolvendo 404 "Tutor não encontrado".
# criar um objeto Pet, adicionar na session e salvar no banco.
# retornar o pet criado, com o id e o tutor_nome.

# No projeto:
# não mexer no PUT nem no DELETE: eles continuam usando o database.py.
# não apagar o import database nem o database.criarTabelas().

# Vou testar assim:

# ligar o servidor com o uvicorn e abrir o /docs
# GET /pets: volta 200 com os pets e o tutor_nome de cada um, e o SELECT aparece no log do Terminal
# GET /pets/2: volta 200 com o pet e o tutor_nome
# GET /pets/999: volta 404 "Pet não encontrado"
# POST /pets com um tutor que existe: volta 201 com id e tutor_nome, e o log mostra INSERT e COMMIT
# POST /pets com tutor_id 999: volta 404 "Tutor não encontrado"
# POST /pets com idade -1: continua voltando 422
# PUT e DELETE /pets/{id}: continuam funcionando
