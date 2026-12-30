# Próxima tarefa: 5.1 Instalar o pwdlib e criar seguranca.py, com as funções de gerar o hash e verificar a senha

# Para estar pronta, precisa:

# Instalar (no Terminal, com o .venv ativo):
# rodar: pip install "pwdlib[argon2]"   (as aspas são necessárias no Terminal do Mac)
# atualizar o requirements.txt: pip freeze > requirements.txt

# No seguranca.py (arquivo novo):
# importar PasswordHash, do pwdlib
# criar um objeto com PasswordHash.recommended()
# criar a função gerar_hash(senha), que recebe a senha e devolve o hash dela
# criar a função verificar_senha(senha, senha_hash), que devolve True ou False
# usar type hints nos parâmetros e no retorno das duas funções
# dica: o objeto tem os métodos .hash(senha) e .verify(senha, senha_hash)

# No resto do projeto:
# não mexer no api.py, no models.py nem no schemas.py: a senha entra neles nas próximas tarefas.

# Vou testar assim (uma linha só, no Terminal, com o .venv ativo):
python -c "from seguranca import gerar_hash, verificar_senha; a = gerar_hash('gato123'); b = gerar_hash('gato123'); print(a); print(b); print(verificar_senha('gato123', a)); print(verificar_senha('errada', a))"

# aparecem dois textos longos, que começam com $argon2id$
# depois aparece True (senha certa) e False (senha errada)
# os dois hashes são da mesma senha. Eles são iguais ou diferentes? Pense no porquê e me conte.
