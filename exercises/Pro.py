
companhias = []
aeroportos = []
voos = []
passageiros =  []
opcao = -1

while opcao != 0:

    print("\n\n _________________________")
    print(" MENU PRINCIPAL")
    print("______________________________")
    print("1 - ADMINISTRAÇÃO")
    print("2 - COMPAINHAS")
    print("3 - PASSAGEIROS")
    print("0 - Sair")
    print("_______________________________")

    opcao = int(input("Escolha o seu perfil: "))

    # Sub-Menu da Administração
    if opcao == 1:

        sub_opcao = -1

        while sub_opcao != 0:

            print("\n\n Sub_Menu Administração")
            print("1 - Inserir Companhia")
            print("2 - Listar Companhias")
            print("3 - Elimininar Companhias")
            print("4 - Ativar/Desativar Companhia")
            print("5 - Inserir Aeroporto")
            print("6 - Listar Aeroportos")
            print(" 7 - Elimininar Aeroportos")
            print("0 - Voltar para o Menu Principal")

            sub_opcao = int(input("Escolha uma opção: "))

            if sub_opcao == 1:
                print("_____Inserir Companhia____")

                nome = input("Nome da companhia: ")
                pais = input("Pais de origem: ")
                contacto = int(input("Contacto: "))
                email = input("Email: ")

             
        # Criar um dicionario com os dados
                companhia = {
                    "id": len(companhias) + 1,
                    "nome": nome,
                    "pais": pais,
                    "contacto": contacto,
                    "email": email,
                    "estado": "Ativa"
                }
         # Guardar o dicionario na lista

                companhias.append(companhia)

                print("\n\nDados salvos com sucesso!")

            elif sub_opcao == 2:
                print("_________Listar Companhias_____________")

                if companhias:
                    for c in companhias:
                        print("ID:", c["id"])
                        print("Nome:", c["nome"])
                        print("País:", c["pais"])
                        print("Contacto:", c["contacto"])
                        print("Email:", c["email"])
                        print("Estado:", c["estado"])
                        print("----------------------")
                else:
                    print("Não existem companhias registadas!")

            elif sub_opcao == 3:
                print("Elimininar Companhias")

            elif sub_opcao == 4:
                print("Ativar/Desativar Companhia")

            elif sub_opcao == 5:
                print("_______Inserir Aeroporto__________")

                nome = input("Nome do aeroporto:")
                codigo = int(input("Codigo do aeroporto:"))
                cidade = input("Cidade: ")
                pais = input("Pais: ")

                aeroporto = {
                    "id": len(aeroportos) + 1,
                    "nome": nome,
                    "codigo": codigo,
                    "cidade": cidade,
                    "pais": pais
                }
                 # Guardar na lista
                aeroportos.append(aeroporto)
                print("\n\nDados salvos com sucesso!")
       

            elif sub_opcao == 6:
                 print("\n\n____________Listar Aeroportos___________")
                 if aeroportos:
                        for a in aeroportos:
                            print("ID:", a["id"])
                            print("Nome:", a["nome"])
                            print("Código:", a["codigo"])
                            print("Cidade:", a["cidade"])
                            print("País:", a["pais"])
                            print("-----------------------------")
                 else:
                    print("Não existem aeroportos registados!")

    # Voos
    elif opcao == 2:

        sub_opcao = -1

        while sub_opcao != 0:

            print("\n\n ________________COMPANHIA DE AVIAÇÃO______________")
            print("1 - Inserir Voo")
            print("2 - Consultar Voos")
            print("3 - Alterar Voo")
            print("4 - Anular Voo")
            print("5 - Consultar Reservas")
            print("0 - Voltar ao Menu Principal")

            sub_opcao = int(input("Escolha uma opção: "))

            if sub_opcao == 1:
                print("________Inserir Voo____________")

                nome = input("Nome do voo:")
                codigo = input("Codigo do voo:")                        
                
                novo_voo = {
                    "id": len(voos) + 1,
                    "nome": nome,
                    "codigo": codigo,
                                    
                    }
#_________________________________
# Guardar na lista
#_________________________________


                voos.append(novo_voo)
                print("\n\n Dados salvos com sucesso ")
            

            elif sub_opcao == 2:
                print("___________Consultar Voos___________")
                for v in voos:
                    print("ID:", v["id"])
                    print("Nome:", v["nome"])
                    print("Código:", v["codigo"])
                    print("----------------------")

            elif sub_opcao == 3:
                print("Alterar Voo")

            elif sub_opcao == 4:
                print("Anular Voo")

            elif sub_opcao == 5:
                print("Consultar Reservas")

            elif sub_opcao == 0:
                print("A regressar ao Menu Principal...")

            else:
                print("Opção inválida!")

#__________________________________
# MENU DO PASSAGEIRO
#_________________________________


    elif opcao == 3:

        sub_opcao = -1

        while sub_opcao != 0:

            print("\n===== MENU DO PASSAGEIRO =====")
            print("1 - Consultar Voos")
            print("2 - Comparar Voos")
            print("3 - Efetuar Reserva")
            print("4 - Consultar Reservas")
            print("5 - Alterar Reserva")
            print("6 - Anular Reserva")
            print("0 - Voltar ao Menu Principal")

            sub_opcao = int(input("Escolha uma opção: "))

            if sub_opcao == 1:
                print("Consultar Voos")

            elif sub_opcao == 2:
                print("Comparar Voos")

            elif sub_opcao == 3:
                print("____________Efetuar Reserva (Passageiro)_____________")
                nome = input("Nome do Passageiro:")
                codigo = int(input("Codigo do Passageiro:"))
                numero =int(input("Quantos Bilhes:"))
                cidadeOri = input("Cidade Origem: ")
                cidadeDis = input("Cidade Destino: ")
                horaPart = int(input("Horário de Partida:"))
                horaCheg = int(input("Horário de Chegada:"))
                
                novo_passageiro = {
                    "id": len(passageiros) + 1,
                    "nome": nome,
                    "codigo": codigo,
                    "numero": numero,
                    "cidadeOrigem": cidadeOri,
                    "cidadeDestino": cidadeDis,
                    "horaPartida": horaPart,
                    "horaChegada": horaCheg
                }

                passageiros.append(novo_passageiro)

                print("Dados guardados com sucesso!")


            elif sub_opcao == 4:
                print("\n\n___________Consultar Reservas____________")
                for p in passageiros:
                    print(p)

            elif sub_opcao == 5:
                print("Alterar Reserva")

            elif sub_opcao == 6:
                print("Anular Reserva")

            elif sub_opcao == 0:
                print("A regressar ao Menu Principal...")

            else:
                print("Opção inválida!")

#____________________________________
# SAIR DO PROGRAMA
#____________________________________

    elif opcao == 0:
        print("\nObrigado por utilizar o sistema!")

    else:
        print("\nOpção inválida! Escolha novamente.")


