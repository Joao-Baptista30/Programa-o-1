
from dados import alunos

def guardar_dados():

    with open("alunos.txt", "w", encoding="utf-8") as ficheiro:

        for aluno in alunos:

            ficheiro.write(
                aluno["nome"] + ";" +
                str(aluno["idade"]) + ";" +
                aluno["curso"] + "\n"
            )

    print("Dados guardados com sucesso!")


def carregar_dados():

    try:
        with open("alunos.txt", "r", encoding="utf-8") as ficheiro:

            for linha in ficheiro:

                dados = linha.strip().split(";")

                if len(dados) == 3:

                    aluno = {
                        "nome": dados[0],
                        "idade": int(dados[1]),
                        "curso": dados[2]
                    }

                    alunos.append(aluno)

    except FileNotFoundError:
        print("Ficheiro ainda não existe.")

