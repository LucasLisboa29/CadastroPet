# Próxima tarefa: 2.6 Update: editar pet no banco (UPDATE)

# Para estar pronta, precisa:

# No banco.py, criar uma função atualizarPet(id, nome, especie, idade).
# Mesmo esquema da inserirPet(): abre a conexão, executa o SQL, dá commit e fecha a conexão.
# O SQL é um UPDATE na tabela pets, mudando nome, especie e idade.
# Usar ? para os valores (consulta parametrizada), nunca f-string dentro do SQL.
# O UPDATE TEM que ter WHERE id = ?. Sem o WHERE, ele altera TODOS os pets do banco.

# No main.py:
# importar atualizarPet() junto com as outras funções do banco.
# a editarPet() passa a usar buscarPets(), e não mais a lista pets.
# se não tiver nenhum pet no banco, mostrar "Nenhum pet cadastrado."
# mostrar os pets com listarPet() e pedir o ID do pet (o número que aparece na lista).
# só aceitar um id que existe no banco; se não existir, avisar e pedir de novo
#   (igual você fez com o id do tutor na cadastrarPet()).
# continua valendo: campo deixado vazio (só Enter) mantém o valor atual.
# a idade continua sendo validada (só número, maior que 0).
# no final, chamar atualizarPet() e mostrar "Pet editado - nome - espécie - idade".
# não mexer ainda em removerPet() (ela vai para o banco na 2.7).

# Vou testar assim:

# rodar python3 main.py, escolher a opção 5 e editar o nome e a idade de um pet
# escolher a opção 4 e conferir que só aquele pet mudou
# fechar o programa, abrir de novo e escolher a opção 4: a edição continua lá
# editar um pet deixando todos os campos vazios: nada muda
# digitar um id que não existe ou uma letra: o programa avisa e pede de novo
# com o banco sem pets, a opção 5 mostra "Nenhum pet cadastrado."
