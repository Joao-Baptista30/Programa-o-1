
# ________________________________
# LISTAS PRINCIPAIS
# ________________________________

companhias = []
aeroportos = []
voos = []
passageiros = []


# _________________________________
# FUNÇÕES DA ADMINISTRAÇÃO
# _________________________________

def inserir_companhia():

    print("\n_____ INSERIR COMPANHIA _____")

    nome = input("Nome da companhia: ")
    pais = input("País de origem: ")
    contacto = input("Contacto: ")
    email = input("Email: ")

    with open("companhias.txt", "a") as ficheiro:
        ficheiro.write(nome + "\n" + pais + "\n" + contacto + "\n" + email +"\n-----------------\n")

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


def inserir_aeroporto():

    print("\n________ INSERIR AEROPORTO _______")

    nome = input("Nome do aeroporto: ")
    codigo = input("Código do aeroporto: ")
    cidade = input("Cidade: ")
    pais = input("País: ")

    aeroporto = {
        "id": len(aeroportos) + 1,
        "nome": nome,
        "codigo": codigo,
        "cidade": cidade,
        "pais": pais
    }

    aeroportos.append(aeroporto)

    print("Aeroporto registado com sucesso!")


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


# _________________________________________
# MENU DA ADMINISTRAÇÃO
# _________________________________________

def menu_administracao():

    opcao = -1

    while opcao != 0:

        print("\n===== MENU ADMINISTRAÇÃO =====")
        print("1 - Inserir Companhia")
        print("2 - Listar Companhias")
        print("3 - Eliminar Companhia")
        print("4 - Ativar/Desativar Companhia")
        print("5 - Inserir Aeroporto")
        print("6 - Listar Aeroportos")
        print("7 - Eliminar Aeroportos")
        print("0 - Voltar")

        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            inserir_companhia()

        elif opcao == 2:
            listar_companhias()

        elif opcao == 3:
            eliminar_companhia()

        elif opcao == 4:
            ativar_desativar_companhia()

        elif opcao == 5:
            inserir_aeroporto()

        elif opcao == 6:
            listar_aeroportos()
        elif opcao == 7:
            eliminar_aeroportos()

        elif opcao == 0:
            print("A regressar ao menu principal...")

        else:
            print("Opção inválida!")


# __________________________________________
# FUNÇÕES DAS COMPANHIAS AÉREAS
# __________________________________________

def inserir_voo():

    print("\n_____ INSERIR VOO _____")

    if len(companhias) == 0:
        print("Registe primeiro uma companhia!")
        return

    listar_companhias()

    id_companhia = int(input("ID da companhia: "))

    companhia_encontrada = None

    for c in companhias:

        if c["id"] == id_companhia and c["estado"] == "Ativa":
            companhia_encontrada = c
            break

    if companhia_encontrada is None:
        print("Companhia inexistente ou desativada!")
        return

    nome = input("Nome do voo: ")
    codigo = input("Código do voo: ")

    novo_voo = {
        "id": len(voos) + 1,
        "nome": nome,
        "codigo": codigo,
        "companhia": companhia_encontrada["nome"]
    }

    voos.append(novo_voo)

    print("Voo registado com sucesso!")


def listar_voos():

    print("\n________ CONSULTAR VOOS __________")

    if len(voos) == 0:
        print("Não existem voos registados!")

    else:

        for v in voos:

            print("ID:", v["id"])
            print("Nome:", v["nome"])
            print("Código:", v["codigo"])
            print("Companhia:", v["companhia"])
            print("-------------------------")

def eliminar_voos():

    print("\n_______ ELIMINAR VOOS________")

    if len(voos) == 0:
        print("Não existem Aeroporto!")

    else:

        listar_voos()

        id_eliminar = int(input("Introduza o ID da Aeroporto: "))

        encontrada = False

        for c in voos:

            if c["id"] == id_eliminar:

                voos.remove(c)

                encontrada = True

                print("Voo eliminada com sucesso!")
                break

        if encontrada == False:
            print("voo não encontrado!")



def menu_companhias():

    opcao = -1

    while opcao != 0:

        print("\n_____________ COMPANHIAS DE AVIAÇÃO ____________")
        print("1 - Inserir Voo")
        print("2 - Consultar Voos")
        print("3 - Alterar Voo")
        print("4 - Eliminar Voo")
        print("5 - Consultar Reservas")
        print("0 - Voltar")

        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            inserir_voo()

        elif opcao == 2:
            listar_voos()

        elif opcao == 3:
            print("Alterar Voo")

        elif opcao == 4:
             eliminar_voos()

        elif opcao == 5:
            consultar_reservas()
            
        elif opcao == 0:
            print("A regressar ao menu principal...")

        else:
            print("Opção inválida!")


# _________________________________________
# FUNÇÕES DOS PASSAGEIROS
# _________________________________________

def efetuar_reserva():

    print("\n_____ EFETUAR RESERVA _____")

    if len(voos) == 0:
        print("Não existem voos disponíveis!")
        return

    listar_voos()

    nome = input("Nome do passageiro: ")
    codigo = input("Código do passageiro: ")
    numero = int(input("Quantidade de bilhetes: "))
    cidade_ori = input("Cidade de origem: ")
    cidade_dis = input("Cidade de destino: ")
    hora_part = input("Horário de partida: ")
    hora_cheg = input("Horário de chegada: ")

    novo_passageiro = {
        "id": len(passageiros) + 1,
        "nome": nome,
        "codigo": codigo,
        "numero": numero,
        "cidadeOrigem": cidade_ori,
        "cidadeDestino": cidade_dis,
        "horaPartida": hora_part,
        "horaChegada": hora_cheg
    }

    passageiros.append(novo_passageiro)

    print("Reserva registada com sucesso!")


def consultar_reservas():

    print("\n_____ CONSULTAR RESERVAS _____")

    if len(passageiros) == 0:
        print("Não existem reservas!")

    else:

        for p in passageiros:

            print("ID:", p["id"])
            print("Nome:", p["nome"])
            print("Código:", p["codigo"])
            print("Bilhetes:", p["numero"])
            print("Origem:", p["cidadeOrigem"])
            print("Destino:", p["cidadeDestino"])
            print("Partida:", p["horaPartida"])
            print("Chegada:", p["horaChegada"])
            print("-------------------------")


def menu_passageiros():

    opcao = -1

    while opcao != 0:

        print("\n===== MENU DO PASSAGEIRO =====")
        print("1 - Consultar Voos")
        print("2 - Comparar Voos")
        print("3 - Efetuar Reserva")
        print("4 - Consultar Reservas")
        print("5 - Alterar Reserva")
        print("6 - Anular Reserva")
        print("0 - Voltar")

        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            listar_voos()

        elif opcao == 2:
            print("Comparar Voos - Por implementar")

        elif opcao == 3:
            efetuar_reserva()

        elif opcao == 4:
            consultar_reservas()

        elif opcao == 5:
            print("Alterar Reserva - Por implementar")

        elif opcao == 6:
            print("Anular Reserva - Por implementar")

        elif opcao == 0:
            print("A regressar ao menu principal...")

        else:
            print("Opção inválida!")


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu_principal():

    opcao = -1

    while opcao != 0:

        print("\n==============================")
        print("          MENU PRINCIPAL        ")
        print("================================")
        print("1 - ADMINISTRAÇÃO")
        print("2 - COMPANHIAS")
        print("3 - PASSAGEIROS")
        print("0 - SAIR")

        opcao = int(input("Escolha o seu perfil: "))

        if opcao == 1:
            menu_administracao()

        elif opcao == 2:
            menu_companhias()

        elif opcao == 3:
            menu_passageiros()

        elif opcao == 0:
            print("Obrigado por utilizar o sistema!")

        else:
            print("Opção inválida!")


# _________________________________________
# EXECUTAR A APLICAÇÃO
# ________________________________________

menu_principal()
