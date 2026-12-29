# Próxima tarefa: 4.3 Criar a session e a função get_db, para usar nas rotas com Depends

# Para estar pronta, precisa:

# No conexao.py:
# importar o sessionmaker, que vem de sqlalchemy.orm.
# criar o SessionLocal com o sessionmaker, ligado à engine (parâmetro bind).
# criar a função get_db, que:
#   1. abre uma session, chamando o SessionLocal
#   2. entrega a session com yield (e não com return)
#   3. fecha a session no final, mesmo se der erro no meio (try / finally)

# No projeto:
# não mexer no api.py, no models.py nem no database.py.
# (o Depends entra nas rotas na próxima tarefa, a 4.4)

# Vou testar assim:

# rodar este comando no Terminal, com o (.venv) ativo (uma linha só):

python -c "from conexao import get_db; from models import Tutor; g = get_db(); db = next(g); print([t.nome for t in db.query(Tutor)]); g.close()"

# aparece uma lista com o nome dos tutores
# a última linha do log termina com ROLLBACK: é o sinal de que a session foi fechada
# ligar o servidor com o uvicorn e fazer GET /pets no /docs: continua voltando 200
