
# IMPORTAR AS FUNÇÕES

from registar import registar_aluno
from listar import listar_alunos
#from pesquisar import pesquisar_aluno
from eliminar import eliminar_aluno
from ficheiros import guardar_dados, carregar_dados


# CARREGAR OS DADOS AO INICIAR
carregar_dados()


# MENU PRINCIPAL

opcao = -1

while opcao != 0:

    print("\n============================")
    print("     GESTÃO DE ALUNOS")
    print("============================")

    print("1 - Registar aluno")
    print("2 - Listar alunos")
    print("3 - Pesquisar aluno")
    print("4 - Eliminar aluno")
    print("5 - Guardar dados")
    print("0 - Sair")

    opcao = int(input("\nEscolha uma opção: "))

    if opcao == 1:

        registar_aluno()

    elif opcao == 2:

        listar_alunos()

    elif opcao == 3:

        pesquisar_aluno()

    elif opcao == 4:

        eliminar_aluno()

    elif opcao == 5:

        guardar_dados()

    elif opcao == 0:

        guardar_dados()
        print("Programa encerrado!")

    else:

        print("Opção inválida!")
