# 2 - Deslocamento (Shift) à Direita: Crie uma função que receba uma lista e um inteiro n.
# A função deve retornar uma nova lista com os elementos deslocados n posições para a direita. Os elementos que "saírem" do final devem reaparecer no início.

def novaLista(listaNumero, n):
    resultado = listaNumero.copy()

    for i in range(n):
        ultimo = resultado.pop()
        resultado.insert(0, ultimo)

    return resultado

listaNumero = [1,2,3,4]

print(novaLista(listaNumero, 2))