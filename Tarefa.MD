# Próxima tarefa: 3.5 POST /tutores e GET /tutores

# Para estar pronta, precisa:

# No projeto:
# no api.py, importar os modelos TutorEntrada e TutorSaida do schemas.py.
# POST /tutores: recebe um TutorEntrada no corpo da requisição, salva com o inserirTutor() do database.py e devolve o tutor criado (com o id) no formato TutorSaida.
# o POST /tutores responde com status 201 (Created), e não com o 200 padrão.
# GET /tutores: busca com o buscarTutores() e devolve a lista de tutores, cada um no formato TutorSaida.
# as duas rotas declaram o formato da resposta com response_model.
# não mexer no SQL do database.py: as rotas só chamam as funções que já existem.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, ligar o servidor com o uvicorn
# abrir http://127.0.0.1:8000/docs no navegador
# POST /tutores com {"nome": "Ana", "telefone": "(34) 90000-0000"}: volta 201 e o tutor com id
# POST /tutores com {"nome": "Bruno"}: volta 201, com telefone null
# POST /tutores com {"nome": ""}: volta 422
# GET /tutores: volta 200 e a lista com os tutores cadastrados
# desligar o servidor (Ctrl + C), ligar de novo e o GET /tutores continua mostrando os mesmos tutores
