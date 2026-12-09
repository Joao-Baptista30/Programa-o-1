
from dados import alunos

def registar_aluno():

    print("\n--- REGISTAR ALUNO ---")

    nome = input("Nome: ")
    idade = int(input("Idade: "))
    curso = input("Curso: ")

    aluno = {
        "nome": nome,
        "idade": idade,
        "curso": curso
    }

    alunos.append(aluno)

    print("Aluno registado com sucesso!")
