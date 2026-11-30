# 2 - Faça um programa para cadastrar clientes no arquivo criado no Exercício 1.

import csv

codigo = input("Codigo: ")
nome = input("Nome: ")
endereco = input("Endereco: ")
fone = input("Telefone: ")

with open("clientes.csv", "a", newline="") as arq:
    csv.writer(arq).writerow([codigo, nome, endereco, fone])

print("Cliente cadastrado")