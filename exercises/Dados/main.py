#Importar Funções do menu Adiministração
from Companias import inserir_companhia
from Companias import guardar_dados_Companias
from Companias import listar_companhias
from Companias import eliminar_companhia
from Companias import ativar_desativar_companhia


from aeroportos import inserir_aeroporto
#from aeroportos import carregar_dadoss
from aeroportos import listar_aeroportos
from aeroportos import eliminar_aeroportos
from aeroportos import guardar_dados_Aeroporto

from voos import inserir_voo
from voos import listar_voos
from voos import eliminar_voos

from passageiros import efetuar_reserva
#from passageiros import carregar_dados_passageiro
from passageiros import consultar_reservas 
from passageiros import guardar_dados


# MENU PRINCIPAL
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
           
           #def menu_administracao():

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
                    guardar_dados_Companias()
                elif opcao == 2:
                    listar_companhias()

                elif opcao == 3:
                    eliminar_companhia()

                elif opcao == 4:
                    ativar_desativar_companhia()

                elif opcao == 5:
                    inserir_aeroporto()
                    guardar_dados_Aeroporto()
                elif opcao == 6:
                    listar_aeroportos()
                elif opcao == 7:
                    eliminar_aeroportos()

                elif opcao == 0:
                    print("A regressar ao menu principal...")

                else:
                    print("Opção inválida!")



        elif opcao == 2:
           # def menu_companhias():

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

        elif opcao == 3:
            #def menu_passageiros():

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
                        guardar_dados()
                    elif opcao == 4:
                        consultar_reservas()

                    elif opcao == 5:
                        print("Alterar Reserva")

                    elif opcao == 6:
                        print("Anular Reserva")

                    elif opcao == 0:
                        print("A regressar ao menu principal...")

                else:
                    print("Opção inválida!")

        elif opcao == 0:
            print("Obrigado por utilizar o sistema!")

        else:
            print("Opção inválida!")



# Chamar a função Principal 


menu_principal()
