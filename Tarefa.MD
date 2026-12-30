# Próxima tarefa: 4.10 Adicionar uma coluna nova em pets com uma segunda migration

# A coluna nova é a raca: texto e opcional (pode ficar vazia).

# Para estar pronta, precisa:

# Antes de mexer no código:
# cadastrar pelo menos 1 pet pelo /docs (POST /pets). Ele vai provar que a migration não apaga os dados.

# No models.py:
# adicionar raca na classe Pet, como texto opcional (dica: você já tem uma coluna assim na classe Tutor)

# Criar a segunda migration (no terminal, com o .venv ativado):
# rodar: alembic revision --autogenerate -m "adiciona raca em pets"
# abrir o arquivo novo em migrations/versions/ e ler antes de aplicar:
# o upgrade() deve só adicionar a coluna raca em pets (add_column), sem criar nem apagar tabela
# o downgrade() deve desfazer isso (drop_column)
# o down_revision deve ser o código da primeira migration: 6c739048307b
# se aparecer algo diferente disso, não siga, me chame.

# Aplicar no banco:
# rodar: alembic upgrade head

# No schemas.py:
# adicionar raca, opcional, em PetEntrada, PetEdicao e PetSaida

# No api.py:
# salvar a raca no POST /pets e no PUT /pets/{id}
# devolver a raca em todas as rotas que respondem com um PetSaida

# No resto do projeto:
# não mudar a primeira migration, o conexao.py nem o migrations/env.py.

# Vou testar assim:

# alembic current: mostra o código da segunda migration com (head) do lado
# GET /pets : o pet cadastrado antes continua lá, com "raca": null
# POST /pets com raca : responde 201 e mostra a raca
# POST /pets sem raca : também responde 201, com "raca": null
# PUT /pets/{id} : muda a raca e responde 200
# GET /pets/{id} : responde 200 e mostra a raca
