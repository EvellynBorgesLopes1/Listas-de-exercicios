# Crie um sistema de cadastro de alunos utilizando dicionários em Python. Para cada aluno, o sistema deverá armazenar seu nome e quatro notas.

# O sistema deverá apresentar um menu de opções para que o usuário possa realizar as seguintes operações:

# -Adicionar um aluno: permitir que o usuário cadastre um novo aluno, informando seu nome e suas quatro notas.
# -Remover um aluno: permitir que o usuário escolha e remova um aluno já cadastrado.
# -Calcular a média de todos os alunos: exibir a média das notas de cada aluno cadastrado.
# -Identificar o aluno com a maior média: informar o nome do aluno que possui a maior média.
# -Exibir todos os alunos: imprimir o nome, as quatro notas e a média de cada aluno cadastrado.
# -Sair do sistema: disponibilizar uma opção para encerrar a execução do programa.

# O programa deverá continuar apresentando o menu e permitindo novas operações até que o usuário escolha a opção de sair.

alunos = {}
opcao = 0

while opcao != 6:
    print("\nCadastro de alunos")
    print("1- Adicionar aluno")
    print("2- Remover aluno")
    print("3- Calcular medias")
    print("4- Aluno maior media")
    print("5- Exibir todos alunos")
    print("6- Sair")

    opcao = int(input("Escolha opcao: "))

    if opcao == 1:
        nome = input("Nome do aluno: ")

        if nome in alunos:
            print("Aluno ja cadastrado")
        else:
            notas = []

            for i in range(4):
                nota = float(input("Digite a nota: "))
                notas.append(nota)

            alunos[nome] = notas
            print("Aluno cadastrado com sucesso")

    elif opcao == 2:
        nome = input("Nome do aluno que deseja remover: ")

        if nome in alunos:
            del alunos[nome]
            print("Aluno removido")
        else:
            print("Aluno nao encontrado")

    elif opcao == 3:
        for nome in alunos:
            media = sum(alunos[nome]) / 4
            print(nome, "- Media:", media)

    elif opcao == 4:
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado")
        else:
            maiorMedia = -1
            melhorAluno = ""

            for nome in alunos:
                media = sum(alunos[nome]) / 4

                if media > maiorMedia:
                    maiorMedia = media
                    melhorAluno = nome

            print("Aluno com maior media:", melhorAluno)
            print("Media:", maiorMedia)

    elif opcao == 5:
        for nome in alunos:
            media = sum(alunos[nome]) / 4

            print("\nNome:", nome)
            print("Notas:", alunos[nome])
            print("Media:", media)

    elif opcao == 6:
        print("Encerrando sistema")

    else:
        print("Opcao invalida")