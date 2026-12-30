# Etapa 4: ORM com SQLAlchemy + PostgreSQL

## 🎯 Objetivo
Trocar o SQL puro do `database.py` por um **ORM** (SQLAlchemy), em que cada tabela vira uma classe Python.
Depois, trocar o SQLite pelo **PostgreSQL**, um banco muito usado nas empresas, e controlar as mudanças nas tabelas com o **Alembic**.
As rotas da API continuam as mesmas: quem usa a API não percebe a troca.

## 📚 O que você vai aprender
- **ORM**: trabalhar com objetos Python em vez de escrever SQL à mão, sabendo qual SQL ele gera por baixo
- **SQLAlchemy**: *engine* (a conexão), modelos (as tabelas) e *session* (a conversa com o banco)
- **Relacionamentos**: ir do pet para o tutor com `pet.tutor`, sem escrever o `JOIN`
- **Injeção de dependência** no FastAPI, com `Depends`
- **PostgreSQL**: um banco que roda como servidor, com usuário e senha
- **Variáveis de ambiente** (`.env`): deixar senhas fora do código e do GitHub
- **Migrations** com Alembic: um "histórico de versões" da estrutura do banco

## ✅ Tarefas (uma de cada vez)

**Parte 1: SQLAlchemy, ainda com o SQLite**
- [x] 4.1 Instalar o `sqlalchemy`, criar a *engine* em `conexao.py` e fazer uma consulta de teste no `pets.db`
- [x] 4.2 Criar os modelos `Tutor` e `Pet` em `models.py`, com o relacionamento entre eles
- [x] 4.3 Criar a *session* e a função `get_db`, para usar nas rotas com `Depends`
- [x] 4.4 Migrar as rotas de tutores (`POST` e `GET`) para o SQLAlchemy
- [x] 4.5 Migrar `POST /pets`, `GET /pets` e `GET /pets/{id}`
- [x] 4.6 Migrar `PUT /pets/{id}` e `DELETE /pets/{id}`, e tirar o `database.py` da API

**Parte 2: PostgreSQL**
- [x] 4.7 Instalar o PostgreSQL no Mac e criar o banco do projeto
- [x] 4.8 Colocar o endereço do banco num arquivo `.env`, fora do Git, e ligar a API ao PostgreSQL

**Parte 3: Alembic**
- [x] 4.9 Configurar o Alembic e criar as tabelas no PostgreSQL com a primeira migration
- [x] 4.10 Adicionar uma coluna nova em `pets` com uma segunda migration
- [ ] 4.11 Testar tudo pelo `/docs` e conferir os status codes, como na 3.10

## 🏁 Como saber que terminou
O CRUD completo funciona pelo `/docs`, com os mesmos status codes da etapa 3, mas agora salvando no **PostgreSQL**.
A API não tem mais SQL escrito à mão, a senha do banco não aparece no GitHub
e a estrutura das tabelas é criada pelas migrations.

## 📝 Minhas anotações
o ORM conversa com o banco, liga uma classe a uma tabela, cada objeto vira uma linha. É possível mexer no banco apenas por python
A migration controla a estrutura do banco e funciona como um histórico de versões: upgrade avança e downgrade volta. Adicionar uma coluna não apaga os dados já cadastrados, mas remover uma coluna apaga os dados que estavam nela.
o .env guarda as informações para se conectar ao banco, onde apenas de forma local é capaz de acessar esse arquivo 