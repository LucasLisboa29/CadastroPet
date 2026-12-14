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

# deletarTutor()
# deletarPets()