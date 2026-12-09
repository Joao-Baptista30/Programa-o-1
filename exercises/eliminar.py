
from dados import alunos

def eliminar_aluno():

    print("\n--- ELIMINAR ALUNO ---")

    nome = input("Nome do aluno: ")

    for aluno in alunos:

        if aluno["nome"].lower() == nome.lower():

            alunos.remove(aluno)

            print("Aluno eliminado com sucesso!")
            return

    print("Aluno não encontrado!")
