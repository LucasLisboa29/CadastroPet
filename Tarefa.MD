# Próxima tarefa: 2.1 Criar o banco e as tabelas tutores e pets

# Para estar pronta, precisa:

# Criar um arquivo novo, banco.py, só para as coisas do banco (o main.py fica como está por enquanto).
# Usar o módulo sqlite3 (já vem com o Python, é só dar import).
# Conectar a um arquivo de banco chamado pets.db (se ele não existir, o sqlite3 cria sozinho).
# Criar uma função criarTabelas() que cria as duas tabelas, usando CREATE TABLE IF NOT EXISTS.

# Tabela tutores:
# id (número inteiro, chave primária, gerado automaticamente)
# nome (texto, obrigatório)
# telefone (texto)

# Tabela pets:
# id (número inteiro, chave primária, gerado automaticamente)
# nome (texto, obrigatório)
# especie (texto, obrigatório)
# idade (número inteiro, obrigatório)
# tutor_id (número inteiro, obrigatório, chave estrangeira que aponta para o id da tabela tutores)

# Não esquecer o commit() depois de criar as tabelas, e fechar a conexão no final.
# Criar um arquivo .gitignore com a linha pets.db (o banco não vai para o GitHub).

# Vou testar assim:

# rodar python3 banco.py duas vezes seguidas (não pode dar erro na segunda vez)
# ver se o arquivo pets.db apareceu na pasta
# no Terminal, rodar: sqlite3 pets.db ".schema"  (precisa mostrar as duas tabelas, com a chave estrangeira)
# rodar git status e ver que o pets.db NÃO aparece na lista
