# 5 - Controle de Qualidade Agrícola: Uma fazenda colhe maçãs e as classifica pelo peso (em gramas). Você receberá a lista de pesos, o peso mínimo para exportação e o peso máximo.
# Retorno exigido: Uma lista contendo os pesos aprovados, uma segunda lista com os pesos descartados, e a porcentagem de perda da safra (número float).

def controle(pesos, pesoMin, pesoMax):
    pesoAprovados = []
    pesoDescartados = []

    for peso in pesos:
        if peso >= pesoMin and peso <= pesoMax:
            pesoAprovados.append(peso)
        else:
            pesoDescartados.append(peso)

    perda = len(pesoDescartados) / len(pesos) *100

    return pesoAprovados, pesoDescartados, perda

pesos = [ 100, 200, 300, 400]


print(controle(pesos, 200, 300))
