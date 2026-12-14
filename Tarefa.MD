# Próxima tarefa: 2.4 Create: cadastrar pet no banco, ligado a um tutor

# Para estar pronta, precisa:

# No banco.py, criar uma função inserirPet(nome, especie, idade, tutor_id) que grava um pet na tabela pets.
# Mesmo esquema da inserirTutor(): abre a conexão, faz o INSERT com ? (consulta parametrizada),
#   dá commit() e fecha a conexão.
# O tutor_id é o id do tutor no banco: é ele que liga o pet ao tutor (chave estrangeira).

# No main.py:
# importar inserirPet() junto com as outras funções do banco.
# a cadastrarPet() passa a checar se existe tutor no banco (com buscarTutores()), e não mais na lista tutores.
#   se não tiver nenhum, continuar mostrando "Cadastre um tutor primeiro."
# na hora de escolher o tutor, mostrar os tutores do banco (listarTutores()) e o usuário digita o id do tutor.
# só aceitar um id que exista no banco. Se digitar um id que não existe, ou letras, pedir de novo.
# chamar inserirPet() com o nome, a espécie, a idade e o id do tutor escolhido.
# não precisa mais criar o objeto Pet nem dar append na lista pets (a listagem de pets vai para o banco na 2.5).

# Vou testar assim:

# rodar python3 main.py e cadastrar um pet (opção 3), escolhendo um tutor pelo id
# tentar escolher um id de tutor que não existe: o programa tem que pedir de novo
# conferir que o pet foi gravado no banco, ligado ao tutor certo:
#   no Terminal, rodar: sqlite3 pets.db "SELECT * FROM pets;"
#   (a última coluna é o tutor_id, e tem que ser o id do tutor que você escolheu)
