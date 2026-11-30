# 1 - Escreva um programa em Python que solicite ao usuário a quantidade N de números
# inteiros que deseja cadastrar. Construa uma lista vazia e preencha-a dinamicamente em
# tempo de execução utilizando o método append(). Em seguida, percorra a lista e exiba:
# (a) o maior e o menor valor digitados; (b) a média aritmética dos elementos; e (c) a
# quantidade de números pares




numeros = []
pares = 0
soma = 0

n = int(input("Quantos numeros deseja cadastrar? "))

if n > 0:
    for i in range(n):
        numero = int(input("Digite um numero: "))
        numeros.append(numero)

    maior = numeros[0]
    menor = numeros[0]

    for numero in numeros:
        if numero > maior:
            maior = numero

        if numero < menor:
            menor = numero

        if numero % 2 == 0:
            pares += 1

        soma += numero

    media = soma / n

    print("Maior numero:", maior)
    print("Menor numero:", menor)
    print("Media:", media)
    print("Quantidade de pares:", pares)
else:
    print("Quantidade invalida")