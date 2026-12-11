from Companias import companhias
from voos import voos
from voos import listar_voos


passageiros = []

# Função Para fazer reserva de voo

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
    

# Adicianar os dados inserios na Lista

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

# Função que faz o tratamentos dos erros dos dados inseridos no ficheiro

"""def carregar_dados_passageiro():

    try:
        with open("Passageiro.txt", "r", encoding="utf-8") as ficheiro:

            for linha in ficheiro:

                passageiros = linha.strip().split(";")

                if len(passageiros) == 4:

                    passageiros = {
                        "nome": passageiros[1],
                        "codigo": int(passageiros[2]),
                        "numero": int(passageiros[3]),
                        "cidadeOrigem": passageiros[4],
                        "cidadeDestino": passageiros[5],
                        "horaPartida": passageiros[6],
                        "horaChegada": passageiros[7]
                    }

                    passageiros.append(passageiros)

    except FileNotFoundError:
        print("Ficheiro ainda não existe.")"""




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

def guardar_dados():

    with open("Passageiro.txt", "a", encoding="utf-8") as ficheiro:

        for passageiro in passageiros:

            ficheiro.write(
                str(passageiro["id"]) + ";" +
                passageiro["nome"] + ";" +
                str(passageiro["codigo"]) + ";" +
                passageiro["numero"] + "numero;" +
                passageiro["cidadeOrigem"] + "cidadeOrigem;" +
                passageiro["cidadeDestino"] + "cidadeDestino;" +
                 passageiro["horaPartida"] + "horaPartida;" +
                passageiro["horaChegada"] + "horaChegada\n"
            )

    print("Dados guardados com sucesso!")