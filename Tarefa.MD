# Próxima tarefa: 4.6 Migrar PUT /pets/{id} e DELETE /pets/{id}, e tirar o database.py da API

# Para estar pronta, precisa:

# No PUT /pets/{id}:
# receber a session como parâmetro, usando Depends com o get_db.
# buscar o pet pelo id com o db.get.
# se o pet não existir, continuar devolvendo 404 "Pet não encontrado".
# trocar nome, especie e idade direto no objeto que veio do banco, e salvar.
# retornar o pet editado, com o id e o tutor_nome.

# No DELETE /pets/{id}:
# receber a session do mesmo jeito.
# buscar o pet pelo id com o db.get.
# se o pet não existir, continuar devolvendo 404 "Pet não encontrado".
# apagar o pet pela session, e salvar.
# continuar devolvendo 204, sem corpo.

# No projeto (só depois que o PUT e o DELETE funcionarem):
# apagar do api.py o import database e o database.criarTabelas().
# não apagar o arquivo database.py: ele só deixa de ser usado pela API.
# não apagar o pets.db: as tabelas já estão criadas nele.

# Vou testar assim:

# ligar o servidor com o uvicorn e abrir o /docs: ele liga sem erro, sem o database.py
# PUT /pets/2: volta 200 com os dados novos, e o log mostra UPDATE e COMMIT
# GET /pets/2: volta 200 com os dados novos (prova que salvou mesmo)
# PUT /pets/999: volta 404 "Pet não encontrado"
# PUT /pets/2 com idade -1: continua voltando 422
# criar um pet de teste com o POST e apagar com o DELETE: volta 204, e o log mostra DELETE e COMMIT
# GET no id do pet apagado: volta 404
# DELETE /pets/999: volta 404 "Pet não encontrado"
