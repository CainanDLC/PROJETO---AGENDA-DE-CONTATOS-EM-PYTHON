AGENDA = {}
def mostrar_contatos():
    if AGENDA:
        for contato in AGENDA:
            print("")
            print("Nome: ", contato)
            print("Telefone: ", AGENDA[contato]['telefone'])
            print("email: ", AGENDA[contato]['email'])
            print("---------------------------------------------")
    else:
        print("A agenda está vazia")    

def adicionar_editar_contato(contato, telefone, email):
    AGENDA[contato] = {
        'telefone': telefone,
        'email': email,
    }
    salvar()
    print()
    print("Contato adicionado/editado com sucesso")
    print()

def remover_contato(contato):
    try:
        AGENDA.pop(contato)
        print("Contato removido com sucesso.")
        salvar()
    except KeyError:
        print("O contato inserido não existe.")

    except Exception as error:
        print("Um erro inesperado aconteceu")
        print(error)

def buscar_contato(a):
        try:
            print("Nome: ", a) #TODO tenho que arrumar isso
            print("Telefone: ", AGENDA[a]["telefone"])
            print("Email: ", AGENDA[a]["email"])
            print("---------------------------------------------")
        except KeyError:
            print("Esse contato não existe.")
            print("")
        except Exception as error:
            print("Um erro inesperado aconteceu")
            print(error)


def exportar_contatos(nome_do_arquivo):
    try:
        with open(nome_do_arquivo, "w") as arquivo:
            for contato in AGENDA:
                telefone = AGENDA[contato]["telefone"]
                email = AGENDA[contato]["email"]
                arquivo.write("{},{},{}\n".format(contato, telefone, email))

        print("Agenda salva com sucesso")
    except:
        print("Algum erro aconteceu na hora de salvar")


def importar_contatos(nome_do_arquivo):
    try:
        with open(nome_do_arquivo, "r") as arquivo:
            linhas = arquivo.readlines()
            for linha in linhas:
                detalhes = linha.strip().split(',')
                nome = detalhes[0]
                telefone = detalhes[1]
                email = detalhes[2]

                adicionar_editar_contato(nome, telefone, email)

    except FileNotFoundError:
        print("Arquivo não existe")
    except Exception as error:
        print("Algum erro inesperado aconteceu")
        print(error)

def ler_detalhes_contato():
    telefone = input("Digite seu Telefone: ")
    email = input("Digite seu email: ")

    return telefone, email


def salvar():
    exportar_contatos('database.csv')

def carregar():
    try:
        with open("database.csv", "r") as arquivo:
            linhas = arquivo.readlines()
            for linha in linhas:
                detalhes = linha.strip().split(',')
                nome = detalhes[0]
                telefone = detalhes[1]
                email = detalhes[2]

                AGENDA[nome] = {
                     'telefone': telefone,
                     'email': email,
                }

        print(">>>>>>>> Database carregado com sucesso.")
        print("{} contatos carregados".format(len(AGENDA)))
    except FileNotFoundError:
        print("Arquivo não existe")
    except Exception as error:
        print("Algum erro inesperado aconteceu")
        print(error)


#Inicio do programa
carregar()

while True:
    opcao =  input("ADICIONAR/EDITAR -- (1)\nREMOVER -- (2)\nMOSTRAR -- (3)\nBUSCAR -- (4)\nEXPORTAR -- (5)\nIMPORTAR -- (6)\nSAIR -- (7): ")

    if opcao == '1':
        nome = input("Digite seu nome: ")
        
        try:
            AGENDA[nome]
            print("Editando contato: ", nome)
        except KeyError:
            print("Adicionando contato: ", nome)
        
        telefone, email = ler_detalhes_contato()
        adicionar_editar_contato(nome, telefone, email)

    elif opcao == '2':
        nome = input("Digite o nome do contato que gostaria de remover: ")
        remover_contato(nome)

    elif opcao == '3':
        mostrar_contatos()
        
    elif opcao == '4':
        busca = input("Digite o nome que deseja buscar: ")
        buscar_contato(busca)

    elif opcao == '5':
        nome_arquivo = input("Digite o nome do arquivo: ")
        exportar_contatos()

    elif opcao == '6':
        nome_arquivo = input("Digite o nome do arquivo: ")
        importar_contatos(nome_arquivo)

    elif opcao == '7':
        break

    else:
        print('Digite uma opcao valida')