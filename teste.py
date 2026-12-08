class Pet:
    def __init__(self, nome: str, especie: str, idade: int):
        self.nome = nome
        self.especie = especie
        self.idade = idade

pets = []

def teste():
    # Cadastrando pets teste
    pet1 = Pet("Tobias", "Cachorro", 8)
    pet2 = Pet("Mia", "Gato", 3)
    pet3 = Pet("Pipoca", "Hamster", 1)
    pet4 = Pet("Thor", "Cachorro", 5)
    pet5 = Pet("Kiwi", "Calopsita", 2)

    pets.append(pet1)
    pets.append(pet2)
    pets.append(pet3)
    pets.append(pet4)
    pets.append(pet5)
teste()

def menu():
    print("----- Menu -----" \
    "\nEscolha uma opção:" \
    "\n1- Cadastrar pet" \
    "\n2- Listar pet" \
    "\n3- Editar pet" \
    "\n4- Remover pet" \
    "\n5- Sair")

def cadastrarPet():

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
    novoPet = Pet(nomePet, especiePet, idadePet)
    pets.append(novoPet)
    print(f"Pet {nomePet} cadastrado! Total: {len(pets)} pets.")

def listarPet():
    x=1
    for pet in pets:
        print(f"{x}. {pet.nome} - {pet.especie} - {pet.idade} anos.")
        x = x+1
    if pets == []:
        print("Nenhum pet cadastrado.")

def editarPet():
    if pets == []:
        print("Nenhum pet cadastrado.")
        return
    listarPet()
    while True:
        try:
            op = int(input("Qual o número do pet que você deseja editar? "))
            if op < 0:
                print("Digite apenas números de pet existêntes\n")
                continue
            elif op == 0:
                print("Digite apenas números de pet existêntes\n")
                continue
            op -= 1
            if (len(pets) - 1) >= op:
                petEscolhido = pets[op]
                break
            else:
                print("Digite apenas números de pet existentes")
        except ValueError:
            print("Digite apenas números de pet existêntes")
            continue

    print(f"Vamos modificar o - {petEscolhido.nome}"\
        "\nSe não quiser modificar o campo deixe-o vazio e aperte Enter")
    nomeNovo = input("Qual nome você quer colocar?"\
                                "\n")
    if nomeNovo != "":
        petEscolhido.nome = nomeNovo

    especieNova = input("Qual a espécie nova?"\
                                "\n")
    if especieNova != "":
        petEscolhido.especie = especieNova

    while True:
        idadeNova = input("Qual a idade nova?")
        if idadeNova == "":
            break
        try:
            idadeNova = int(idadeNova)
            if idadeNova > 0:
                petEscolhido.idade = idadeNova
                break
            else:
                print("Valor inválido!!")
                continue
        except ValueError:
            print("Preencha com números")
            continue
    print(f"Pet editado - {petEscolhido.nome} - {petEscolhido.especie} - {petEscolhido.idade}")

def removerPer():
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

while True:
    menu()
    x = input("Escolha uma opção: ")
    try:
        numero = int(x)
    except ValueError:
        print("Opção inválida")
        continue
    if numero == 1:
        cadastrarPet()
    elif numero == 2:
        listarPet()
    elif numero == 3:
        editarPet()
    elif numero == 4:
        removerPer()
    elif numero == 5:
        print("saindo...")
        break
    else:
        print("Opção inválida") 
