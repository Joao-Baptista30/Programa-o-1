aeroportos = []


# Função Para inserir Aeroporto

def inserir_aeroporto():

    print("\n________ INSERIR AEROPORTO _______")

    nome = input("Nome do aeroporto: ")
    codigo = input("Código do aeroporto: ")
    cidade = input("Cidade: ")
    pais = input("País: ")

# Abrir um Ficheiro do tipo txt. e guardadr os dados inseridos

    with open("Aeroportos.txt","a" ) as ficheiro:
        ficheiro.white(nome + "\n" + codigo + "\n" + cidade + "\n" + pais +"\n-----------------\n")


# Adicianar os dados inserios na Lista
    aeroporto = {
        "id": len(aeroportos) + 1,
        "nome": nome,
        "codigo": codigo,
        "cidade": cidade,
        "pais": pais
    }

    aeroportos.append(aeroporto)
    print("Aeroporto registado com sucesso!")


# Função que faz o tratamentos dos erros dos dados inseridos no ficheiro

"""def carregar_dadoss():

        try:
            with open("Aeroportos.txt", "r", encoding="utf-8") as ficheiro:

                for linha in ficheiro:

                    aeroportos = linha.strip().split(";")

                    if len(aeroportos) == 4:

                        aeroportos = {
                            "nome": aeroportos[1],
                            "codigo": int(aeroportos[2]),
                            "cidade": aeroportos[3],
                            "pais": aeroportos[4]
                        }

                        aeroportos.append(aeroportos)

        except FileNotFoundError:
            print("Ficheiro ainda não existe.")"""



# Função Listar Aeroportos

def listar_aeroportos():

    print("\n_______ LISTAR AEROPORTOS _________")

    if len(aeroportos) == 0:
        print("Não existem aeroportos registados!")

    else:

        for a in aeroportos:

            print("ID:", a["id"])
            print("Nome:", a["nome"])
            print("Código:", a["codigo"])
            print("Cidade:", a["cidade"])
            print("País:", a["pais"])
            print("-------------------------")

# Função Elimininar Aeroportos

def eliminar_aeroportos():

    print("\n________ ELIMINAR AEROPORTO________")

    if len(aeroportos) == 0:
        print("\nNão existem Aeroporto!\n")

    else:

        listar_aeroportos()

        id_eliminar = int(input("Introduza o ID da Aeroporto: "))

        encontrada = False

        for c in aeroportos:

            if c["id"] == id_eliminar:

                aeroportos.remove(c)

                encontrada = True

                print("Aeroporto eliminada com sucesso!")
                break

        if encontrada == False:
            print("Aeroporto não encontrada!")

def guardar_dados_Aeroporto():

    with open("Aeroporto.txt", "a", encoding="utf-8") as ficheiro:

        for aeroporto in aeroportos:

            ficheiro.write(
                aeroportos["id"] + ";" +
                str(aeroportos["nome:"]) + ";" +
                aeroportos["codigo:"] + ";" +
                aeroportos["cidade:"] + ";" +   
                aeroportos["pais:"] + "\n"
            )

    print("Dados guardados com sucesso!")


