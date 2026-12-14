# Próxima tarefa: 2.3 Read: listar tutores do banco (SELECT)

# Para estar pronta, precisa:

# No banco.py, criar uma função buscarTutores() que lê todos os tutores da tabela tutores.
# A função abre a conexão, faz o SELECT, pega os resultados e fecha a conexão.
# Para pegar os resultados, usar cursor.fetchall(): ele devolve uma lista de tuplas,
#   uma tupla por linha da tabela, no formato (id, nome, telefone).
# A função retorna (return) essa lista.
# Não precisa de commit() aqui: SELECT só lê, não muda nada no banco.

# No main.py:
# importar buscarTutores() junto com o inserirTutor().
# a função listarTutores() passa a mostrar os tutores que vêm do banco, e não mais da lista tutores.
# cada linha mostra o id do banco, o nome e o telefone. Ex.: 1. Ana - 1111
# se o banco não tiver nenhum tutor, continuar mostrando "Nenhum tutor cadastrado."

# Vou testar assim:

# rodar python3 main.py e escolher a opção 2 (Listar tutores)
#   (precisa aparecer os tutores que já estão no pets.db, mesmo sem cadastrar nada nessa execução)
# cadastrar mais 1 tutor e listar de novo: ele tem que aparecer
# fechar, abrir o programa de novo e listar: os tutores continuam lá
