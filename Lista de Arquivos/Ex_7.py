# 7 - Gerenciador CRUD de Produtos
# Desenvolva um sistema de controle de estoque em Python nativo que armazene
# registros de produtos em um arquivo estruturado ‘produtos.csv’, contendo os campos:
# • codigo,
# • descricao
# • preco.
# a) O programa deve apresentar um menu interativo permitindo realizar todas as
# operações do ciclo de vida dos dados no arquivo.
# b) Antes de inserir um novo produto, abra o arquivo em modo leitura e percorra os
# registros para buscar se o ‘codigo’ informado já existe. Se não existir, abra o
# Instituto Federal de Mato Grosso do Sul
# Lista de Exercícios
# arquivo no modo anexo e adicione o novo registro ao final sem apagar os
# dados anteriores.
# c) O programa também deve permitir a procura, atualização e remoção de um
# registro

import csv

with open("produtos.csv", "a+", newline="") as arq:
    if arq.tell() == 0:
        csv.writer(arq).writerow(["codigo", "descricao", "preco"])

while True:
    print("\n1 - Cadastrar\n2 - Listar\n3 - Buscar")
    print("4 - Atualizar\n5 - Remover\n6 - Sair")

    opcao = input("Opcao: ")

    if opcao == "6":
        break

    with open("produtos.csv", "r") as arq:
        produtos = list(csv.reader(arq))

    if opcao == "2":
        for produto in produtos[1:]:
            print(produto)
        continue

    codigo = input("Codigo: ")
    encontrado = None

    for produto in produtos[1:]:
        if produto[0] == codigo:
            encontrado = produto

    if opcao == "1":
        if encontrado:
            print("Produto ja existe")
        else:
            descricao = input("Descricao: ")
            preco = float(input("Preco: "))

            with open("produtos.csv", "a", newline="") as arq:
                csv.writer(arq).writerow([codigo, descricao, preco])

    elif encontrado:
        if opcao == "3":
            print(encontrado)

        elif opcao == "4":
            encontrado[1] = input("Nova descricao: ")
            encontrado[2] = float(input("Novo preco: "))

        elif opcao == "5":
            produtos.remove(encontrado)

        if opcao == "4" or opcao == "5":
            with open("produtos.csv", "w", newline="") as arq:
                csv.writer(arq).writerows(produtos)
    else:
        print("Produto nao encontrado")