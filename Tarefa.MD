# Próxima tarefa: 3.9 DELETE /pets/{id}: remover um pet

# Para estar pronta, precisa:

# No projeto:
# DELETE /pets/{id}: recebe o id pela URL (não tem corpo na requisição).
# verificar ANTES de remover se o pet existe (com o buscarPetPorId()); se não existir, responder 404 com "Pet não encontrado".
# remover com o removerPetBanco(), que já existe no database.py.
# quando der certo, responder com status 204 (No Content) e sem corpo: a função não devolve nada.
# sem response_model, porque não há dados na resposta.
# não mexer no SQL das funções que já existem no database.py.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, ligar o servidor com o uvicorn
# abrir http://127.0.0.1:8000/docs no navegador
# POST /pets para criar um pet de teste e anotar o id dele
# DELETE /pets/{id} com esse id: volta 204, sem corpo
# GET /pets/{id} com o mesmo id: volta 404 (o pet foi removido do banco)
# DELETE /pets/{id} com o mesmo id de novo: volta 404 com {"detail": "Pet não encontrado"}
# GET /pets: os outros pets continuam lá
