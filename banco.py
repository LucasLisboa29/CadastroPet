import sqlite3

def criarTabelas ():
    #Abre o arquivo do banco 
    conexao = sqlite3.connect("pets.db")
    #É o objeto que executa os comandos SQL. Funciona quase que uma caneta fora da IDE
    cursor = conexao.cursor()

    #Criando as tabelas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tutores(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT 
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            especie TEXT NOT NULL,
            idade INTEGER NOT NULL,
            tutor_id INTEGER NOT NULL,
            FOREIGN KEY (tutor_id) REFERENCES tutores(id))
    """)

    conexao.commit()
    conexao.close()

def inserirTutor(nome, telefone):
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO tutores (nome, telefone) VALUES (?, ?)",
        (nome, telefone))
    conexao.commit()
    conexao.close()

def buscarTutores():
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT * FROM tutores")
    listaTutores = cursor.fetchall()
    conexao.close()
    return listaTutores

def inserirPet(nome, especie, idade, tutor_id):
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO pets (nome, especie, idade, tutor_id) VALUES (?, ?, ?, ?)",
        (nome, especie, idade, tutor_id)
    )
    conexao.commit()
    conexao.close()

def contarPets ():
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT COUNT(*) FROM pets"
    )
    total = cursor.fetchone()[0]
    conexao.close()
    return total

def buscarPets():
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT pets.id, pets.nome, pets.especie, pets.idade, tutores.nome FROM pets
        JOIN tutores ON pets.tutor_id = tutores.id
    """)
    listaPets = cursor.fetchall()
    conexao.close()
    return listaPets

def atualizarPet(id, nome, especie, idade):
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute("""
        UPDATE pets
        SET nome = ?, especie = ?, idade = ?
        WHERE id = ?
    """, (nome, especie, idade, id))
    conexao.commit()
    conexao.close()

def removerPetBanco(id):
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute("""
        DELETE FROM pets
        WHERE id = ?
    """, (id,))
    conexao.commit()
    conexao.close()
    
criarTabelas()
    
def deletarPets():
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute(
        "DELETE FROM pets"
    )
    conexao.commit()
    conexao.close()

def deletarTutor():
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()
    cursor.execute(
        "DELETE FROM tutores"
    )
    conexao.commit()
    conexao.close()

def inserirDados():
    conexao = sqlite3.connect("pets.db")
    conexao.execute("PRAGMA foreign_keys = ON")  # liga a checagem da FOREIGN KEY
    cursor = conexao.cursor()

    # 1º os tutores (os pets dependem deles)
    tutores = [
        ("Ana Souza", "(34) 99876-1234"),
        ("Carlos Mendes", "(34) 99123-5678"),
        ("Juliana Rocha", "(34) 98765-4321"),
    ]
    cursor.executemany(
        "INSERT INTO tutores (nome, telefone) VALUES (?, ?)",
        tutores
    )

    # 2º os pets, apontando para o id do tutor
    pets = [
        ("Thor", "Cachorro", 4, 1),   # da Ana
        ("Mel", "Gato", 2, 1),        # da Ana
        ("Bob", "Cachorro", 7, 2),    # do Carlos
        ("Luna", "Gato", 1, 3),       # da Juliana
        ("Pipoca", "Coelho", 3, 3),   # da Juliana
    ]
    cursor.executemany(
        "INSERT INTO pets (nome, especie, idade, tutor_id) VALUES (?, ?, ?, ?)",
        pets
    )

    conexao.commit()
    conexao.close()
# deletarTutor()
# deletarPets()
# inserirDados()
