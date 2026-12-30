# Próxima tarefa: 4.9 Configurar o Alembic e criar as tabelas no PostgreSQL com a primeira migration

# Para estar pronta, precisa:

# Na instalação (com o .venv ativado):
# instalar o Alembic: pip install alembic
# atualizar o requirements.txt com pip freeze > requirements.txt

# Criar a estrutura do Alembic (no terminal, na raiz do projeto):
# rodar: alembic init migrations
# isso cria a pasta migrations/ e o arquivo alembic.ini

# No migrations/env.py (já vem pronto, você só ajusta):
# importar a Base do models.py e a engine do conexao.py
# trocar target_metadata = None pelo metadata da sua Base (Base.metadata)
# na função run_migrations_online, fazer a variável connectable receber a sua engine, no lugar do engine_from_config(...)

# No alembic.ini:
# não mudar nada. A senha não pode aparecer aqui.

# Criar a primeira migration:
# rodar: alembic revision --autogenerate -m "cria tabelas tutores e pets"
# abrir o arquivo criado em migrations/versions/ e ler: o upgrade() deve criar as tabelas tutores e pets
# se o upgrade() tiver só um pass, algo no env.py está errado: não siga, me chame.

# Aplicar no banco:
# rodar: alembic upgrade head

# No resto do projeto:
# não mudar o api.py, o models.py nem o conexao.py.

# Vou testar assim:

# alembic current: mostra o código da sua migration com (head) do lado
# no PostgreSQL: existem as tabelas tutores, pets e alembic_version (essa o Alembic cria sozinho)
# GET /tutores : responde 200 com uma lista vazia [] (os dados antigos ficaram no pets.db, é o certo)
# POST /tutores : cria um tutor e responde com o mesmo status code de antes
# git status: a pasta migrations e o alembic.ini aparecem, para ir para o Git
