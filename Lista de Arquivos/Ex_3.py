# 3 - Faça um programa que inclua recebimentos no arquivo criado no Exercício 1,
# devendo verificar se o cliente já se encontra cadastrado.



import csv

codigo = input("Codigo do cliente: ")
existe = False

with open("clientes.csv", "r") as arq:
    leitor = csv.reader(arq)
    next(leitor)

    for cliente in leitor:
        if cliente[0] == codigo:
            existe = True

if existe:
    numero = input("Numero do documento: ")
    valor = float(input("Valor: "))
    emissao = input("Data de emissao: ")
    vencimento = input("Data de vencimento: ")

    with open("recebimentos.csv", "a", newline="") as arq:
        csv.writer(arq).writerow([numero, valor, emissao, vencimento, codigo])

    print("Recebimento cadastrado")
else:
    print("Cliente nao encontrado")