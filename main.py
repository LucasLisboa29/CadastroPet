class Pet:
    def __init__(self, nome: str, especie: str, idade: int):
        self.nome = nome
        self.especie = especie
        self.idade = idade

pets = []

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
    elif numero in [3,4]:
        print("Em breve!!")
    elif numero == 5:
        print("saindo...")
        break
    else:
        print("Opção inválida") 
