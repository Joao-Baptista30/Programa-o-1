from Companias import companhias
from Companias import listar_companhias

voos = []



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
