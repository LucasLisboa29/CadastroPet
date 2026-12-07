class Pet:
    def __init__(self, nome: str, especie: str, idade: int):
        self.nome = nome
        self.especie = especie
        self.idade = idade

pets = []

# def cadastrarPet():
#     print("Olá! Vamos cadastrar um pet. ")
#     nomePet = input("Qual o nome do pet? ")
#     print(f"{nomePet}, Gravado!!")
#     especiePet = input("Qual a espécie? ")
#     print(f"{especiePet}, Gravado!!")
#     idadePet = input("Qual a idade? ")

#     novoPet = Pet(nomePet, especiePet, idadePet)
#     pets.append(novoPet)
#     print(f"Pet {nomePet} cadastrado! Total: {len(pets)} pets.")

# cadastrarPet()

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

x = 4

print(type(x))
