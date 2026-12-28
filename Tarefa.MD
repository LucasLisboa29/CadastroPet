# Próxima tarefa: 3.10 Testar tudo pelo /docs e conferir os status codes de cada caso

# Para estar pronta, precisa:

# No projeto:
# não tem código novo: a tarefa é testar a API inteira pelo /docs.
# ANTES de clicar em Execute, escrever o status que você espera. DEPOIS, escrever o que voltou.
# olhar o status em "Server response" (o que voltou de verdade), não na lista "Responses" (só exemplos da documentação).
# se algum resultado for diferente do esperado, descobrir o motivo antes de seguir.
# escrever em "Minhas anotações", no etapas/03-api-fastapi.md, o que significam 200, 201, 204, 404 e 422.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, ligar o servidor com o uvicorn
# abrir http://127.0.0.1:8000/docs no navegador

# Tutores:
# 1. POST /tutores com dados válidos           | esperado:      | voltou:
# 2. POST /tutores com nome vazio ("")         | esperado:      | voltou:
# 3. GET /tutores                              | esperado:      | voltou:

# Pets:
# 4. POST /pets com dados válidos (anotar o id)| esperado:      | voltou:
# 5. POST /pets com idade -1                   | esperado:      | voltou:
# 6. POST /pets com tutor_id 9999              | esperado:      | voltou:
# 7. GET /pets                                 | esperado:      | voltou:
# 8. GET /pets/{id} com o id anotado           | esperado:      | voltou:
# 9. GET /pets/9999                            | esperado:      | voltou:
# 10. PUT /pets/{id} com dados válidos         | esperado:      | voltou:
# 11. PUT /pets/{id} com nome vazio ("")       | esperado:      | voltou:
# 12. PUT /pets/9999 com dados válidos         | esperado:      | voltou:

# Os dados continuam salvos?
# 13. desligar o servidor (Control + C no Terminal), ligar de novo e fazer GET /pets/{id}: o pet editado continua lá?

# Remover:
# 14. DELETE /pets/{id} com o id anotado       | esperado:      | voltou:
# 15. DELETE /pets/{id} com o mesmo id de novo | esperado:      | voltou:
