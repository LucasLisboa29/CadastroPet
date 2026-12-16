# Próxima tarefa: 3.1 Criar o ambiente virtual, instalar fastapi e uvicorn e gerar o requirements.txt

# Para estar pronta, precisa:

# No Terminal, dentro da pasta do projeto:
# criar um ambiente virtual chamado .venv usando o Python 3.15 (python3 -m venv .venv).
# ativar o ambiente (source .venv/bin/activate). O nome (.venv) aparece no começo da linha.
# conferir que o python do ambiente é o 3.15 (python --version).
# instalar o fastapi e o uvicorn com o pip (pip install "fastapi[standard]").
# gerar o arquivo requirements.txt com as bibliotecas instaladas (pip freeze > requirements.txt).

# No projeto:
# criar um arquivo .gitignore com a linha .venv/ (a pasta do ambiente não vai para o GitHub).
# git status não mostra a pasta .venv, mas mostra requirements.txt e .gitignore.

# Vou testar assim:

# fechar o Terminal, abrir de novo, ativar o ambiente: (.venv) aparece
# python --version mostra 3.15
# pip list mostra fastapi e uvicorn
# requirements.txt existe e tem fastapi e uvicorn dentro
