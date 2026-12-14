# Próxima tarefa: 2.5 Read: listar pets com o nome do tutor (SELECT com JOIN)

# Para estar pronta, precisa:

# No banco.py, criar uma função buscarPets() que devolve a lista de pets do banco.
# Mesmo esquema da buscarTutores(): abre a conexão, faz o SELECT, pega tudo com fetchall(),
#   fecha a conexão e dá return na lista.
# O SELECT tem que usar JOIN entre pets e tutores, para trazer o NOME do tutor junto com o pet
#   (e não só o tutor_id).
# A ligação entre as duas tabelas é: pets.tutor_id = tutores.id
# Cada linha que volta deve ter: id do pet, nome do pet, espécie, idade e nome do tutor.

# No main.py:
# importar buscarPets() junto com as outras funções do banco.
# a listarPet() passa a usar buscarPets(), e não mais a lista pets.
# mostrar cada pet assim: "1. Tobias - Cachorro - 8 anos - Tutor: Lucas"
#   (o número do começo é o id do pet no banco, igual você fez nos tutores)
# se não tiver nenhum pet no banco, mostrar "Nenhum pet cadastrado."
# não mexer ainda em editarPet() e removerPet() (elas vão para o banco na 2.6 e na 2.7).

# Vou testar assim:

# rodar python3 main.py, cadastrar 2 tutores e alguns pets ligados a tutores diferentes
# escolher a opção 4 e conferir que cada pet aparece com o nome do tutor certo
# fechar o programa, abrir de novo e escolher a opção 4: os pets continuam lá
# com o banco sem pets, a opção 4 mostra "Nenhum pet cadastrado."
