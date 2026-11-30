# 9- Escala Crítica de Plantão Médico: Um hospital fornece uma lista onde cada elemento
# é uma sublista com os dias do mês em que um médico específico pode trabalhar. O
# diretor quer saber qual é o dia do mês que tem a menor cobertura de profissionais.
# Retorno exigido: O dia (número) com a menor quantidade de médicos
# disponíveis e uma lista com os índices (IDs) dos médicos que farão plantão
# nesse dia crítico



def escalaMedica(medicos, quantidadeDias):
    diaCritico = 0
    menorQuantidade = len(medicos) + 1
    medicosDisponiveis = []

    for dia in range(1, quantidadeDias + 1):
        disponiveis = []

        for i in range(len(medicos)):
            if dia in medicos[i]:
                disponiveis.append(i)

        if len(disponiveis) < menorQuantidade:
            menorQuantidade = len(disponiveis)
            diaCritico = dia
            medicosDisponiveis = disponiveis

    return diaCritico, medicosDisponiveis


medicos = [
    [1, 2, 3, 4],
    [1, 3, 4],
    [2, 3, 4],
    [1, 3]
]

print(escalaMedica(medicos, 4))