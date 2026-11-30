# 5 - Faça um programa que altere o cadastro de clientes do Exercício 1. O usuário deve
# informar o código do cliente que será alterado.

import csv

codigo = input("Codigo do cliente: ")

with open("clientes.csv", "r") as arq:
    clientes = list(csv.reader(arq))

for cliente in clientes[1:]:
    if cliente[0] == codigo:
        cliente[1] = input("Novo nome: ")
        cliente[2] = input("Novo endereco: ")
        cliente[3] = input("Novo telefone: ")

with open("clientes.csv", "w", newline="") as arq:
    csv.writer(arq).writerows(clientes)