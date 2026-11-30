# Exercício 1: Soma Recursiva de Lista

# Escreva uma função recursiva que receba uma lista de números inteiros e retorne a soma de todos os seus elementos sem utilizar o comando 'sum()' nem laços 'for/while'.

def somaLista(numeros):
    if len(numeros) == 0:
        return 0

    return numeros[0] + somaLista(numeros[1:])


numeros = [1, 2, 3, 4, 5]

resultado = somaLista(numeros)

print("Soma:", resultado)