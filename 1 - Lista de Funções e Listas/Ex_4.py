# 4 - Merge de Listas Ordenadas: Desenvolva uma função que receba duas listas que já estão ordenadas de forma crescente. A função deve retornar uma única lista contendo todos os elementos de ambas, também ordenada. Não é permitido concatenar e aplicar algoritmo de ordenação depois.

def ordenadas(lista1, lista2):
    resultado = []
    
    i = 0
    j = 0

    while i < len(lista1) and j < len(lista2):
        if lista1[i] < lista2[j]:
            resultado.append(lista1[i])
            i += 1
        else:
            resultado.append(lista2[j])
            j += 1 

    resultado.extend(lista1[i:])
    resultado.extend(lista2[j:])

    return resultado

lista1 = [2, 4, 6, 8]
lista2 = [1, 3, 5, 7,9]

print(ordenadas(lista1, lista2))