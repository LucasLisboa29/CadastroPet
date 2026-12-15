# Próxima tarefa: 2.7 Delete: remover pet do banco (DELETE)

# Para estar pronta, precisa:

# No banco.py, criar uma função removerPetBanco(id).
# Mesmo esquema da atualizarPet(): abre a conexão, executa o SQL, dá commit e fecha a conexão.
# O SQL é um DELETE na tabela pets.
# Usar ? para o valor (consulta parametrizada), nunca f-string dentro do SQL.
# O DELETE TEM que ter WHERE id = ?. Sem o WHERE, ele apaga TODOS os pets do banco.
# Atenção: mesmo com um valor só, o segundo argumento do execute() tem que ser uma tupla.

# No main.py:
# importar removerPetBanco() junto com as outras funções do banco.
# a removerPet() passa a usar buscarPets(), e não mais a lista pets.
# se não tiver nenhum pet no banco, mostrar "Nenhum pet cadastrado."
# mostrar os pets com listarPet() e pedir o ID do pet (o número que aparece na lista).
# só aceitar um id que existe no banco; se não existir, avisar e pedir de novo
#   (igual você fez na editarPet()).
# continua valendo: mostrar o nome do pet escolhido e perguntar "Você tem certeza?" (s/n).
# se for 's': chamar removerPetBanco(), mostrar "Removendo nome" e listar os pets de novo.
# se for 'n': mostrar "Remoção cancelada!!" e não apagar nada.
# não apagar ainda a lista pets = [] do topo (isso é a 2.8).

# Vou testar assim:

# rodar python3 main.py, escolher a opção 6, remover um pet e responder 's'
# a lista que aparece em seguida não tem mais esse pet
# fechar o programa, abrir de novo e escolher a opção 4: o pet continua removido
# remover outro pet respondendo 'n': nada é apagado
# digitar um id que não existe ou uma letra: o programa avisa e pede de novo
# com o banco sem pets, a opção 6 mostra "Nenhum pet cadastrado."
