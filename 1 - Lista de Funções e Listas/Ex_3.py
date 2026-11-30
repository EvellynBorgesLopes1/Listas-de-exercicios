# 3 - Concatenação Alternada: Desenvolva uma função que receba duas listas (de
# tamanhos possivelmente diferentes) e retorne uma única lista intercalando os elementos
# de ambas até o fim da menor, adicionando o restante da maior ao final.

def alternada(lista1, lista2):
    resultado = []
    menor = min(len(lista1),len(lista2))

    for i in range(menor):
        resultado.append(lista1[i])
        resultado.append(lista2[i])

    resultado.extend(lista1[menor:])
    resultado.extend(lista2[menor:])

    return resultado

lista1 = [1,2,3,4]
lista2 = [5,6,7,8,9]



print(alternada(lista1, lista2))