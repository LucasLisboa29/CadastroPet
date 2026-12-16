# Próxima tarefa: 2.8 Apagar as listas em memória e testar tudo fechando e abrindo o programa

# Para estar pronta, precisa:

# No main.py:
# apagar a lista pets = [] do topo do arquivo.
# conferir que nenhuma função usa mais listas em memória: todas pegam os dados do banco
#   (buscarPets(), buscarTutores(), contarPets()).
# rodar o programa depois de apagar e ver se aparece algum NameError.
#   Se aparecer, leia a mensagem: ela diz o nome da variável e a linha onde ela é usada.

# Vou testar assim (fazer tudo em ordem, com o programa rodando "do zero"):

# rodar python3 main.py e cadastrar um tutor (opção 1)
# cadastrar um pet ligado a esse tutor (opção 3)
# fechar o programa, abrir de novo: opção 2 mostra o tutor e opção 4 mostra o pet
# editar esse pet (opção 5), fechar, abrir de novo: a edição continua lá
# remover esse pet (opção 6), fechar, abrir de novo: ele continua removido
# em cada pergunta, digitar uma letra onde se espera número, um id que não existe
#   e deixar campo vazio: o programa avisa e não trava (nenhum Traceback na tela)
