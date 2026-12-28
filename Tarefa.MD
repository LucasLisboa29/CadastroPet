# Próxima tarefa: 3.8 PUT /pets/{id}: editar um pet

# Para estar pronta, precisa:

# No projeto:
# no schemas.py, criar um modelo PetEdicao com nome, especie e idade, com as mesmas validações do PetEntrada (sem tutor_id: o PUT não troca o tutor do pet).
# PUT /pets/{id}: recebe o id pela URL e os dados novos pelo corpo (PetEdicao).
# verificar ANTES de atualizar se o pet existe (com o buscarPetPorId()); se não existir, responder 404 com "Pet não encontrado".
# atualizar com o atualizarPet(), que já existe no database.py.
# devolver o pet já atualizado, no formato PetSaida (com o tutor_nome), com status 200.
# a rota declara o formato da resposta com response_model.
# não mexer no SQL das funções que já existem no database.py.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, ligar o servidor com o uvicorn
# abrir http://127.0.0.1:8000/docs no navegador
# GET /pets para ver o id de um pet que existe
# PUT /pets/{id} com esse id e dados novos: volta 200 e o pet atualizado, com tutor_nome
# GET /pets/{id} com o mesmo id: mostra os dados novos (ficou salvo no banco)
# PUT /pets/9999: volta 404 com {"detail": "Pet não encontrado"}
# PUT /pets/{id} com "idade": "abc": volta 422 e o pet não muda
