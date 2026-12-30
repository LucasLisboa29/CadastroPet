# Próxima tarefa: 4.11 Testar tudo pelo /docs e conferir os status codes, como na 3.10

# Para estar pronta, precisa:

# No projeto:
# não tem código novo: a tarefa é testar a API inteira pelo /docs, agora salvando no PostgreSQL.
# ANTES de clicar em Execute, escrever o status que você espera. DEPOIS, escrever o que voltou.
# olhar o status em "Server response" (o que voltou de verdade), não na lista "Responses" (só exemplos da documentação).
# se algum resultado for diferente do esperado, descobrir o motivo antes de seguir.
# escrever em "Minhas anotações", no etapas/04-orm-postgresql.md, com as suas palavras: o que é ORM, o que é uma migration e para que serve o .env.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, ligar o servidor com o uvicorn
# abrir http://127.0.0.1:8000/docs no navegador

# Tutores:
# 1. POST /tutores com dados válidos (anotar o id)  | esperado:      | voltou:
# 2. POST /tutores com nome vazio ("")              | esperado:      | voltou:
# 3. GET /tutores                                   | esperado:      | voltou:

# Pets:
# 4. POST /pets com raca (anotar o id)              | esperado:      | voltou:
# 5. POST /pets sem raca                            | esperado:      | voltou:
# 6. POST /pets com idade -1                        | esperado:      | voltou:
# 7. POST /pets com tutor_id 9999                   | esperado:      | voltou:
# 8. GET /pets                                      | esperado:      | voltou:
# 9. GET /pets/{id} com o id anotado                | esperado:      | voltou:
# 10. GET /pets/9999                                | esperado:      | voltou:
# 11. PUT /pets/{id} com dados válidos e outra raca | esperado:      | voltou:
# 12. PUT /pets/{id} com nome vazio ("")            | esperado:      | voltou:
# 13. PUT /pets/9999 com dados válidos              | esperado:      | voltou:

# Os dados continuam salvos?
# 14. desligar o servidor (Control + C no Terminal), ligar de novo e fazer GET /pets/{id}: o pet editado continua lá?

# Remover:
# 15. DELETE /pets/{id} com o id anotado            | esperado:      | voltou:
# 16. DELETE /pets/{id} com o mesmo id de novo      | esperado:      | voltou:
