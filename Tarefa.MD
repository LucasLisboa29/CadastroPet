# Próxima tarefa: 4.8 Colocar o endereço do banco num arquivo .env, fora do Git, e ligar a API ao PostgreSQL

# Para estar pronta, precisa:

# Na instalação (com o .venv ativado):
# instalar o driver do PostgreSQL: pip install "psycopg[binary]"
# atualizar o requirements.txt com pip freeze > requirements.txt
# o python-dotenv, que lê o .env, já está instalado.

# No .gitignore (fazer ANTES de criar o .env):
# adicionar uma linha com .env

# No .env (arquivo novo, na raiz do projeto):
# ter uma variável DATABASE_URL com o endereço do banco, neste formato:
# DATABASE_URL=postgresql+psycopg://usuario:senha@localhost:5432/nome_do_banco
# trocar usuario, senha e nome_do_banco pelos que você criou na 4.7.
# se a senha tiver símbolos como @ : / # ou %, me chame: eles atrapalham o endereço.

# No .env.example (arquivo novo, este VAI para o Git):
# ter a mesma variável, mas com valores de mentira, para mostrar o que precisa ser preenchido.

# No conexao.py:
# carregar o .env com load_dotenv() (da biblioteca dotenv).
# ler a DATABASE_URL com os.getenv.
# criar a engine com essa variável, no lugar do "sqlite:///pets.db".
# a senha não pode aparecer aqui.

# No resto do projeto:
# não mudar o api.py nem o models.py.
# não criar as tabelas: quem vai criar é o Alembic, na 4.9.

# Vou testar assim:

# git status: o .env.example aparece, o .env não
# GET / : responde 200
# GET /tutores : dá erro 500, e o terminal mostra que a tabela "tutores" não existe (é o certo por enquanto: a API chegou no PostgreSQL, que ainda está vazio)
