# Etapa 3: API REST com FastAPI

## 🎯 Objetivo
Trocar o menu do Terminal por uma **API**: em vez de digitar opções, outros programas (ou você, pelo navegador)
fazem **requisições HTTP** para cadastrar, listar, editar e remover tutores e pets.
O banco SQLite da etapa 2 continua sendo usado, com o mesmo SQL puro.

## 📚 O que você vai aprender
- **Ambiente virtual** (`venv`), `pip` e `requirements.txt`: instalar bibliotecas só para este projeto
- O que é uma **API REST**: rotas, métodos HTTP (`GET`, `POST`, `PUT`, `DELETE`) e **JSON**
- **Status codes**: 200, 201, 404 e 422, e quando usar cada um
- **FastAPI**: criar rotas com decorators (`@app.get`, `@app.post`…)
- **Uvicorn**: o servidor que deixa a API rodando
- **Pydantic**: descrever o formato dos dados que entram e saem, e validar automaticamente
- **Swagger** (`/docs`): a documentação automática onde dá para testar a API clicando

## ✅ Tarefas (uma de cada vez)
- [x] 3.1 Criar o ambiente virtual, instalar `fastapi` e `uvicorn` e gerar o `requirements.txt`
- [x] 3.2 Primeira rota: `GET /` respondendo um JSON, e abrir o `/docs` no navegador
- [x] 3.3 Separar o acesso ao banco num arquivo `database.py`, reaproveitando as funções da etapa 2
- [x] 3.4 Criar os modelos Pydantic de tutor e de pet (o que entra e o que sai)
- [x] 3.5 `POST /tutores` e `GET /tutores`
- [x] 3.6 `POST /pets` e `GET /pets` (com o nome do tutor)
- [x] 3.7 `GET /pets/{id}`, respondendo **404** quando o pet não existe
- [x] 3.8 `PUT /pets/{id}`: editar um pet
- [x] 3.9 `DELETE /pets/{id}`: remover um pet
- [x] 3.10 Testar tudo pelo `/docs` e conferir os status codes de cada caso

## 🏁 Como saber que terminou
Com o servidor rodando, você faz o CRUD completo de tutores e pets pelo `/docs`.
Dado inválido volta **422**, id que não existe volta **404**, cadastro volta **201**,
e tudo continua salvo no banco depois de desligar e ligar o servidor.

## 📝 Minhas anotações
_Escreva aqui o que aprendeu e as dúvidas que surgirem._
Status significados: 2xx deu certo
                     4xx deu erro 
200 - deu certo, aqui está a resposta. 
201 - deu certo, algo novo foi criado. 
204 - deu certo, não tem nada para devolver. 
404 - deu erro, não encontrado. GET/pets/9999
422 - deu erro, não passou na validação. POST/pets/-1

