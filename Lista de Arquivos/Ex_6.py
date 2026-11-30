# 6 - Faça um programa que apresente o seguinte menu de opções:
# 1. Criar
# 2. Incluir
# 3. Sair
# Digite a opção desejada
# Na opcão 1: criar um arquivo com os campos: numero, nome, nota1 e nota2.
# Na opção 2: incluir todos os dados digitados, podendo haver repetição. No final
# da inclusão após pressionar ENTER o programa deve mostrar todos os registros
# cadastrados, calcular e mostrar a média das notas de cada registro (Lendo do
# arquivo).


import csv

while True:
    print("\n1 - Criar\n2 - Incluir\n3 - Sair")
    opcao = input("Opcao: ")

    if opcao == "1":
        with open("alunos.csv", "a+", newline="") as arq:
            if arq.tell() == 0:
                csv.writer(arq).writerow(["numero", "nome", "nota1", "nota2"])

    elif opcao == "2":
        with open("alunos.csv", "a", newline="") as arq:
            while True:
                numero = input("Numero (ENTER para terminar): ")

                if numero == "":
                    break

                nome = input("Nome: ")
                n1 = float(input("Nota 1: "))
                n2 = float(input("Nota 2: "))

                csv.writer(arq).writerow([numero, nome, n1, n2])

        with open("alunos.csv", "r") as arq:
            leitor = csv.reader(arq)
            next(leitor)

            for aluno in leitor:
                media = (float(aluno[2]) + float(aluno[3])) / 2
                print(aluno, "Media:", media)

    elif opcao == "3":
        break