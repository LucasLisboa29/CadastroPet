# Próxima tarefa: 1.8 Criar a classe Tutor e ligar cada pet a um tutor

# Para estar pronta, precisa:

# Tudo continuar no main.py.
# Criar a classe Tutor com nome e telefone (com type hints, igual à classe Pet).
# Criar uma lista tutores = [], separada da lista pets.
# Cada Pet passa a ter um atributo tutor, que guarda o OBJETO Tutor (não só o nome dele).

# Novo menu:
# 1- Cadastrar tutor
# 2- Listar tutores
# 3- Cadastrar pet
# 4- Listar pet
# 5- Editar pet
# 6- Remover pet
# 7- Sair

# Cadastrar tutor: perguntar nome e telefone e guardar na lista tutores.
# Listar tutores: mostrar numerado (1. Nome - Telefone). Se vazia, mostrar "Nenhum tutor cadastrado."
# Cadastrar pet: depois de nome, espécie e idade, mostrar a lista de tutores numerada e perguntar o número do tutor.
# Se não houver nenhum tutor, mostrar "Cadastre um tutor primeiro." e voltar para o menu, sem perguntar nada.
# Listar pet: mostrar também o nome do tutor (1. Rex - Cão - 3 anos - Tutor: Ana).

# Editar e remover continuam funcionando.

# Vou testar assim, e nada pode travar o programa:

# escolher "Cadastrar pet" logo ao abrir, sem nenhum tutor (precisa aparecer a mensagem)
# escolher "Listar tutores" logo ao abrir (precisa aparecer "Nenhum tutor cadastrado.")
# cadastrar 2 tutores, cadastrar 1 pet para cada um e listar os pets (cada um com o tutor certo)
# no número do tutor, digitar letras, 0 e um número maior do que a quantidade de tutores (não pode travar, precisa avisar que é inválido)
# editar um pet e listar de novo (o tutor continua aparecendo)
# remover um pet e listar os tutores (o tutor continua cadastrado)
