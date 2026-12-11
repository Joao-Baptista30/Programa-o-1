companhias = []



# Função Inserir os dados e guardar num ficheiro

def inserir_companhia():

    print("\n_____ INSERIR COMPANHIA _____")

    nome = input("Nome da companhia: ")
    pais = input("País de origem: ")
    contacto = input("Contacto: ")
    email = input("Email: ")


# Adicianar os dados inserios na Lista

    companhia = {
        "id": len(companhias) + 1,
        "nome": nome,
        "pais": pais,
        "contacto": contacto,
        "email": email,
        "estado": "Ativa"
    }

    companhias.append(companhia)

    print("Companhia registada com sucesso!")


# Função que faz o tratamentos dos erros dos dados inseridos no ficheiro

"""def carregar_dados():

    try:
        with open("companhias.txt", "r", encoding="utf-8") as ficheiro:

            for linha in ficheiro:

                companhias = linha.strip().split(";")

                if len(companhias) == 4:

                    companhias = {
                        "nome": companhias[1],
                        "Pais": companhias[2],
                        "contacto": companhias[3],
                        "Email": companhias[4]

                    }

                    companhias.append(companhias)

    except FileNotFoundError:
        print("Ficheiro ainda não existe.")"""


# Função que lista as Companias inseridas

def listar_companhias():

    print("\n_____ LISTAR COMPANHIAS _____")

    if len(companhias) == 0:
        print("Não existem companhias registadas!")

    else:
        for c in companhias:

            print("ID:", c["id"])
            print("Nome:", c["nome"])
            print("País:", c["pais"])
            print("Contacto:", c["contacto"])
            print("Email:", c["email"])
            print("Estado:", c["estado"])
            print("-------------------------")


def eliminar_companhia():

    print("\n________ ELIMINAR COMPANHIA ________")

    if len(companhias) == 0:
        print("Não existem companhias!")

    else:

        listar_companhias()

        id_eliminar = int(input("Introduza o ID da companhia: "))

        encontrada = False

        for c in companhias:

            if c["id"] == id_eliminar:

                companhias.remove(c)

                encontrada = True

                print("Companhia eliminada com sucesso!")
                break

        if encontrada == False:
            print("Companhia não encontrada!")



def ativar_desativar_companhia():

    print("\n_____ ATIVAR / DESATIVAR COMPANHIA _____")

    if len(companhias) == 0:
        print("Não existem companhias registadas!")
        return

    listar_companhias()

    id_companhia = int(input("Introduza o ID da companhia: "))

    for c in companhias:

        if c["id"] == id_companhia:

            if c["estado"] == "Ativa":
                c["estado"] = "Desativada"

            else:
                c["estado"] = "Ativa"

            print("Novo estado:", c["estado"])
            return

    print("Companhia não encontrada!")


def guardar_dados_Companias():

    with open("Companias.txt", "w", encoding="utf-8") as ficheiro:

        for comp in companhias:

            ficheiro.write(
                str(comp["id"]) + ";" +
                comp["nome"] + ";" +
                comp["pais"] + ";" +
                str(comp["contacto"]) + ";" +
                comp["email"] + ";" + "\n"
            )

    print("Dados guardados com sucesso!")


