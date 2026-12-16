# Próxima tarefa: 3.3 Separar o acesso ao banco num arquivo database.py, reaproveitando as funções da etapa 2

# Para estar pronta, precisa:

# No projeto:
# criar um arquivo novo database.py (o banco.py e o main.py da etapa 2 ficam como estão).
# trazer do banco.py só as funções que a API vai usar: criar as tabelas, inserir e buscar tutores, inserir e buscar pets, atualizar pet e remover pet.
# não trazer as funções de teste (deletarPets, deletarTutor, inserirDados) nem o contarPets.
# criar uma função conectar() que abre o pets.db, liga a checagem da FOREIGN KEY (PRAGMA foreign_keys = ON) e devolve a conexão.
# todas as outras funções usam conectar() em vez de repetir sqlite3.connect("pets.db").
# as funções de inserir (tutor e pet) devolvem o id do registro que acabou de ser criado (dica: cursor.lastrowid).
# não deixar nenhuma chamada solta no arquivo (como o criarTabelas() no meio do banco.py): o database.py só define funções.
# no api.py, importar o database e chamar a função de criar tabelas uma vez, logo depois de criar o app.

# Vou testar assim:

# no Terminal, com o (.venv) ativo, abrir o Python interativo digitando python
# import database
# database.buscarTutores() e database.buscarPets(): aparecem os dados que já estão no pets.db
# database.inserirTutor("Teste", "(34) 90000-0000"): devolve um número (o id novo)
# sair do Python interativo com exit()
# subir o servidor com fastapi dev api.py: sobe sem erro e o GET / continua funcionando
# rodar o main.py: o menu da etapa 2 continua funcionando como antes
