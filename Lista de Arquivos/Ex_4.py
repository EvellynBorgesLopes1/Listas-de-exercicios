# 4 - Faça um programa que exclua clientes e, consequentemente, todos os seus
# recebimentos, do arquivo criado no Exercício l.

import csv

codigo = input("Codigo do cliente: ")

with open("clientes.csv", "r") as arq:
    clientes = list(csv.reader(arq))

with open("recebimentos.csv", "r") as arq:
    recebimentos = list(csv.reader(arq))

with open("clientes.csv", "w", newline="") as arq:
    escritor = csv.writer(arq)
    escritor.writerow(clientes[0])

    for cliente in clientes[1:]:
        if cliente[0] != codigo:
            escritor.writerow(cliente)

with open("recebimentos.csv", "w", newline="") as arq:
    escritor = csv.writer(arq)
    escritor.writerow(recebimentos[0])

    for rec in recebimentos[1:]:
        if rec[4] != codigo:
            escritor.writerow(rec)

print("Exclusao finalizada")