# Próxima tarefa: 4.2 Criar os modelos Tutor e Pet em models.py, com o relacionamento entre eles

# Para estar pronta, precisa:

# No conexao.py:
# apagar a consulta de teste (o bloco do with) e o text do import. Fica só a engine.
# (o models.py vai ser usado junto com esse arquivo, e o import roda tudo o que está nele)

# No projeto:
# criar o arquivo models.py.
# criar nele a classe Base, que herda de DeclarativeBase.
# criar a classe Tutor, ligada à tabela tutores, com: id, nome e telefone (o telefone pode ser vazio).
# criar a classe Pet, ligada à tabela pets, com: id, nome, especie, idade e tutor_id.
# o tutor_id é uma chave estrangeira que aponta para tutores.id.
# criar o relacionamento dos dois lados: pet.tutor (um tutor) e tutor.pets (uma lista de pets).
# os nomes das tabelas e das colunas precisam ser iguais aos que já existem no pets.db.
# não mexer no api.py nem no database.py: a API continua funcionando como está.

# Vou testar assim:

# rodar este comando no Terminal, com o (.venv) ativo (uma linha só):

python -c "from sqlalchemy.orm import Session; from conexao import engine; from models import Pet, Tutor; s = Session(engine); print([(p.nome, p.tutor.nome) for p in s.query(Pet)]); print([(t.nome, len(t.pets)) for t in s.query(Tutor)])"

# aparece uma lista com o nome de cada pet e o nome do tutor dele
# aparece uma lista com o nome de cada tutor e quantos pets ele tem
# ligar o servidor com o uvicorn e fazer GET /pets no /docs: continua voltando 200
