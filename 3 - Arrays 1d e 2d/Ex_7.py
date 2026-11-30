# 7 - Dada a matriz nativa 3x2 `matriz = [[1, 2], [3, 4], [5, 6]]`: (a) Permita que o usuário
# atualize o valor da linha 1, coluna 0 para 99; (b) Escreva uma função que construa e
# retorne a matriz transposta (tamanho 2x3), onde as linhas da matriz original viram
# colunas.

def transpor(matriz):
    transposta = []

    for j in range(len(matriz[0])):
        linha = []

        for i in range(len(matriz)):
            linha.append(matriz[i][j])

        transposta.append(linha)

    return transposta


matriz = [[1, 2], [3, 4], [5, 6]]

print("Matriz original:", matriz)

valor = int(input("Digite o novo valor da linha 1, coluna 0: "))

matriz[1][0] = valor

print("Matriz atualizada:", matriz)
print("Matriz transposta:", transpor(matriz))