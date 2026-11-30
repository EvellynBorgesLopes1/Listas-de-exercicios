# 1 - Faça um programa para criar os arquivos a seguir:
# Clientes: Cod_Cli, Nome, Endereco, Fone
# Recebimentos: Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli.

import csv

with open("clientes.csv", "a+", newline="") as arq:
    if arq.tell() == 0:
        csv.writer(arq).writerow(["Cod_Cli", "Nome", "Endereco", "Fone"])

with open("recebimentos.csv", "a+", newline="") as arq:
    if arq.tell() == 0:
        csv.writer(arq).writerow(["Num_doc", "Valor_doc", "Data_Emissao", "Data_Vencimento", "Cod_Cli"])

print("Arquivos criados")