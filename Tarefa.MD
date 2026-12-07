# Próxima tarefa: 1.6 Update: editar um pet

# Para estar pronta, precisa:

# Tudo continuar no main.py.
# Criar uma função só para editar (do mesmo jeito que você fez com cadastrarPet e listarPet).

# A opção 3 do menu:
# 1. Mostrar a lista de pets numerada (pode reaproveitar a função listarPet).
# 2. Perguntar o número do pet que a pessoa quer editar.
# 3. Perguntar o novo nome, a nova espécie e a nova idade.
# 4. Se a pessoa deixar um campo em branco (só apertar Enter), esse campo continua com o valor antigo.
# 5. No fim, mostrar uma mensagem de que o pet foi editado.

# Se a lista estiver vazia, mostrar "Nenhum pet cadastrado." e voltar para o menu, sem perguntar nada.

# A idade nova segue a mesma regra do cadastro: só número maior que 0.

# As opções 1 e 2 continuam funcionando. A opção 4 continua com "Em breve!!".

# Vou testar assim, e nada pode travar o programa:

# escolher 3 logo ao abrir, sem nenhum pet (precisa aparecer a mensagem)
# cadastrar 2 pets, escolher 3, editar o pet 2 trocando tudo, e depois escolher 2 (o pet 2 precisa aparecer com os dados novos, e o pet 1 igual a antes)
# editar um pet deixando o nome e a espécie em branco e trocando só a idade (o nome e a espécie precisam continuar os antigos)
# no número do pet, digitar letras, 0 e um número maior do que a quantidade de pets (não pode travar, precisa avisar que é inválido)
# na idade nova, digitar letras e 0 (não pode travar, precisa pedir de novo)
