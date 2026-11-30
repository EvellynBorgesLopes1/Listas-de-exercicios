# 3 - Crie um vetor com 10 números inteiros de 1 a 10. Utilizando a técnica de fatiamento
# (slicing) do Python: (a) Gere uma sublista contendo apenas os elementos localizados
# nos índices pares; (b) Gere uma sublista contendo apenas os números ímpares (por
# valor); (c) Crie uma cópia da lista inteira invertida sem utilizar o método `.reverse()`

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

indicesPares = numeros[::2]
numerosImpares = numeros[::2]
invertida = numeros[::-1]

print("Lista original:", numeros)
print("Indices pares:", indicesPares)
print("Numeros impares:", numerosImpares)
print("Lista invertida:", invertida)