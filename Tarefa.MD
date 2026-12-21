# Próxima tarefa: 3.7 GET /pets/{id}, respondendo 404 quando o pet não existe

# Para estar pronta, precisa:

# No projeto:
# no database.py, criar uma função buscarPetPorId(id), com SELECT ... WHERE pets.id = ? e o mesmo JOIN do buscarPets(), que devolve a linha do pet com o nome do tutor (ou None se não existir).
# GET /pets/{id}: recebe o id pela URL (parâmetro de caminho), busca com o buscarPetPorId() e devolve o pet no formato PetSaida.
# se o pet não existir, responder 404 com HTTPException (importada do fastapi) e uma mensagem em "detail", por exemplo "Pet não encontrado".
# a rota declara o formato da resposta com response_model.
# (pendente da 3.6) POST /pets: verificar ANTES de inserir se o tutor_id existe (com o buscarTutorPorId()); se não existir, responder 404 com "Tutor não encontrado" e não salvar nada.
# não mexer no SQL das funções que já existem no database.py.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, ligar o servidor com o uvicorn
# abrir http://127.0.0.1:8000/docs no navegador
# GET /pets para ver o id de um pet que existe
# GET /pets/{id} com esse id: volta 200 e o pet com tutor_nome
# GET /pets/9999: volta 404 com {"detail": "Pet não encontrado"}
# GET /pets/abc: volta 422 (id não é número)
# POST /pets com "tutor_id": 9999: volta 404 com {"detail": "Tutor não encontrado"}, e o GET /pets mostra que nenhum pet novo foi salvo
