# Próxima tarefa: 1.7 Delete: remover um pet

# Para estar pronta, precisa:

# Tudo continuar no main.py.
# Criar uma função só para remover (do mesmo jeito que você fez com cadastrarPet, listarPet e editarPet).

# A opção 4 do menu:
# 1. Mostrar a lista de pets numerada (pode reaproveitar a função listarPet).
# 2. Perguntar o número do pet que a pessoa quer remover.
# 3. Perguntar se a pessoa tem certeza (s/n), mostrando o nome do pet.
# 4. Se responder "s", remover o pet da lista e mostrar uma mensagem de que o pet foi removido.
# 5. Se responder "n", não remover nada e mostrar uma mensagem de que a remoção foi cancelada.

# Se a lista estiver vazia, mostrar "Nenhum pet cadastrado." e voltar para o menu, sem perguntar nada.

# As opções 1, 2 e 3 continuam funcionando. Tirar o "Em breve!!" do menu.

# Vou testar assim, e nada pode travar o programa:

# escolher 4 logo ao abrir, sem nenhum pet (precisa aparecer a mensagem)
# cadastrar 3 pets, escolher 4, remover o pet 2 e depois escolher 2 (só os pets 1 e 3 aparecem, numerados como 1 e 2)
# escolher 4, responder "n" na confirmação e depois escolher 2 (nenhum pet sumiu)
# no número do pet, digitar letras, 0 e um número maior do que a quantidade de pets (não pode travar, precisa avisar que é inválido)
# na confirmação, digitar algo que não seja "s" nem "n" (não pode travar, precisa perguntar de novo)
# remover todos os pets e escolher 2 (precisa aparecer "Nenhum pet cadastrado.")
