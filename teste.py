from banco import inserirTutor, buscarTutores, inserirPet, contarPets, buscarPets, atualizarPet

class Tutor:
    def __init__(self, nome:str, telefone:str):
        self.nome = nome
        self.telefone = telefone

class Pet:
    def __init__(self, nome: str, especie: str, idade: int, tutor:Tutor):
        self.nome = nome
        self.especie = especie
        self.idade = idade
        self.tutor = tutor
            

def menu():
    print("----- Menu -----"
          "\nEscolha uma opção:"
          "\n1- Cadastrar tutor"
          "\n2- Listar tutores"
          "\n3- Cadastrar pet"
          "\n4- Listar pet"
          "\n5- Editar pet"
          "\n6- Remover pet"
          "\n7- Sair")

def cadastrarPet():
    tutores = buscarTutores()
    if tutores == []:
        print("Cadastre um tutor primeiro.")
        return
    print("Olá! Vamos cadastrar um pet!" \
    "\nPrimeiro.")
    nomePet = input("Qual o nome do pet? ")
    if nomePet == "":
        return
    print(f"Gravado! {nomePet}, que lindo!!")
    especiePet = input("Agora me diga a espécie: ")
    if especiePet == "":
        return
    print(f"Anotado! Um(a) {especiePet}!!")
    while True:
        try:
            idadePet = int(input("Qual a idade dele(a)? "))
            if idadePet > 0:
                break
            else:
                print("Apenas números válidos")
                continue
        except ValueError:
            print("Apenas números!!")
            continue
    # Pegar os IDs que estão cadastrados no banco, [0] -> indíce dos IDs do banco, [1] -> nome, [2] -> telefone
    ids_validos = [t[0]for t in tutores]

    print ("Tutores cadastrados:")
    listarTutores()
    while True:
        try: 
            tutorId = int(input("Qual o id do tutor do pet?"))
        except ValueError:
            print("Digite apenas números")
            continue 

        if tutorId in ids_validos:
            break
        else:
            print("Não existe tutor com esse id.")

    inserirPet(nomePet, especiePet, idadePet, tutorId)
    print(f"Pet {nomePet} cadastrado!! Total de pets: {contarPets()}" )

def listarPet():
    listaPet = buscarPets()
    if listaPet == []:
        print("Nenhum pet cadastrado.")
        return 
    for p in listaPet:
        print(f"{p[0]}. {p[1]} - {p[2]} - {p[3]} anos - Tutor: {p[4]}")

def editarPet():
    pets = buscarPets()
    if pets == []:
        print("Nenhum pet cadastrado.")
        return 

    #Buscando os ids cadastrado nos pets
    ids_validos = [p[0] for p in pets]

    #Escolhendo um id válido 
    listarPet()
    while True:
        try:
            idEscolhido = int(input("Digite o id do pet que você deseja alterar: "))
        except ValueError:
            print(("Digite apenas o número do id"))
            continue
        if idEscolhido in ids_validos:
            break 
        else:
            print("Digite algum número válido")
            continue

    for p in pets:
        if p[0] == idEscolhido:
            petAtual = p
            break 

    nomeNovo = input("Qual o nome novo? ")
    if nomeNovo == "":
        nomeNovo = petAtual[1]

    especieNova = input("Qual a especie nova? ")
    if especieNova == "":
        especieNova = petAtual[2]

    while True:
        try:
            idadeNova = input("Qual a idade nova? ")
            if idadeNova == "":
                idadeNova = petAtual[3]
                break
            else:
                idadeNova = int(idadeNova)
        except ValueError:
            print("Digite apenas números")
            continue
        if idadeNova >= 0:
            break
        else:
            print("Digite apenas idades válidas")
            continue

    atualizarPet(petAtual[0], nomeNovo, especieNova, idadeNova)
    print(f"Pet editado - {pets[idEscolhido-1][1]} - {pets[idEscolhido-1][2]} - {pets[idEscolhido-1][3]}.")

            
def removerPet():
    if pets == []:
        print("Nenhum pet cadastrado.")
        return
    listarPet()
    while True:
        try:
            op = int(input("Qual o número do pet que você deseja remover? "))
            if op < 0:
                print("Digite apenas números de pet existentes\n")
                continue
            elif op == 0:
                print("Digite apenas números de pet existentes\n")
                continue
            op -= 1
            if (len(pets) - 1) >= op:
                petEscolhido = pets[op]
                break
            else:
                print("Digite apenas números de pet existentes")
        except ValueError:
            print("Digite apenas números de pet existentes")
            continue
    print(f"{petEscolhido.nome} - Escolhido")
    while True:
        op = input("Você tem certeza?"
        "\ns - Sim"
        "\nn - Não"
        "\n")
        if op in ['s','n']:
            break
        else:
            print("Digite apenas 's'ou 'n'.")
            continue
    if op == 's':
        print(f"Removendo {petEscolhido.nome}")
        pets.remove(petEscolhido)
        print("Lista atualizada:")
        listarPet()
    if op == 'n':
        print("Remoção cancelada!!")
        return

def cadastrarTutor():
    nomeTutor = input("Qual o nome do tutor?: ")
    if nomeTutor == "":
        return
    telefoneTutor = input("Qual o telefone do tutor?: ")
    novoTutor = Tutor(nomeTutor,telefoneTutor)
    inserirTutor(nomeTutor, telefoneTutor)
    print(f"Gravado!! Novo tutor {novoTutor.nome}!!")

def listarTutores():
    listaTutores = buscarTutores()
    if listaTutores == []:
        print("Nenhum tutor cadastrado.")
        return
    for id, nome, telefone in listaTutores:
        print(f"{id}. {nome} - {telefone}")

while True:
    menu()
    x = input("Escolha uma opção: ")
    try:
        numero = int(x)
    except ValueError:
        print("Opção inválida")
        continue
    if numero == 1:
        cadastrarTutor()
    elif numero == 2:
        listarTutores()
    elif numero == 3:
        cadastrarPet()
    elif numero == 4:
        listarPet()
    elif numero == 5:
        editarPet()
    elif numero == 6:
        removerPet()
    elif numero == 7:
        print("saindo...")
        break
    else:
        print("Opção inválida")


