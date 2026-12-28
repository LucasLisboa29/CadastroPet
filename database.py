import sqlite3

def conectar():
    conexao = sqlite3.connect("pets.db")
    cursor = conexao.cursor()    
    cursor.execute("PRAGMA foreign_keys = ON")
    return conexao

def criarTabelas ():
    conexao = conectar()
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
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO tutores (nome, telefone) VALUES (?, ?)",
        (nome, telefone))
    tutor_id = cursor.lastrowid
    conexao.commit()
    conexao.close()
    return tutor_id

def buscarTutores():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT * FROM tutores")
    listaTutores = cursor.fetchall()
    conexao.close()
    return listaTutores

def inserirPet(nome, especie, idade, tutor_id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO pets (nome, especie, idade, tutor_id) VALUES (?, ?, ?, ?)",
        (nome, especie, idade, tutor_id)
    )
    pet_id = cursor.lastrowid
    conexao.commit()
    conexao.close()
    return pet_id

def buscarPets():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT pets.id, pets.nome, pets.especie, pets.idade, tutores.nome FROM pets
        JOIN tutores ON pets.tutor_id = tutores.id
    """)
    listaPets = cursor.fetchall()
    conexao.close()
    return listaPets

def atualizarPet(id, nome, especie, idade):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        UPDATE pets
        SET nome = ?, especie = ?, idade = ?
        WHERE id = ?
    """, (nome, especie, idade, id))
    conexao.commit()
    conexao.close()

def removerPetBanco(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        DELETE FROM pets
        WHERE id = ?
    """, (id,))
    conexao.commit()
    conexao.close()

def buscarTutorPorId(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT *
        FROM tutores
        WHERE id = ?
    """, (id,))
    tutor = cursor.fetchone()
    conexao.close()
    return tutor

def buscarPetPorId(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT pets.id, pets.nome, pets.especie, pets.idade, tutores.nome
        FROM pets
        JOIN tutores ON pets.tutor_id = tutores.id
        WHERE pets.id = ?
    """, (id,))
    pet = cursor.fetchone()
    conexao.close()
    return pet 