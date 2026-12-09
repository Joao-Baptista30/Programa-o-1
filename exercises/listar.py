
from dados import alunos

def listar_alunos():

    print("\n--- LISTA DE ALUNOS ---")

    if len(alunos) == 0:
        print("Não existem alunos.")

    else:
        for aluno in alunos:

            print("--------------------")
            print("Nome:", aluno["nome"])
            print("Idade:", aluno["idade"])
            print("Curso:", aluno["curso"])
