# 1 - Média Móvel: Escreva uma função que receba uma lista de números e um número
# inteiro k (tamanho da janela). A função deve retornar uma lista com as médias de cada
# sublista contígua de tamanho k.

def media_movel(listaNumeros,k):
    resultado = []

    for i in range(len(listaNumeros) - k + 1):
        janela = listaNumeros[i:i+k]
        media = sum(janela)/ k
        resultado.append(media)

    return resultado

listaNumeros = [4, 6, 8, 10,]
k = 2

print(media_movel(listaNumeros, k))
