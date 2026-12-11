# Importar Funções do menu Adiministração
from Companias import inserir_companhia
from Companias import carregar_dados
from Companias import listar_companhias
from Companias import eliminar_companhia
from Companias import ativar_desativar_companhia


from aeroportos import inserir_aeroporto
from aeroportos import carregar_dadoss
from aeroportos import listar_aeroportos
from aeroportos import eliminar_aeroportos

from voos import inserir_voo
from voos import listar_voos
from voos import eliminar_voos

from passageiros import efetuar_reserva
from passageiros import carregar_dados_passageiro
from passageiros import consultar_reservas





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