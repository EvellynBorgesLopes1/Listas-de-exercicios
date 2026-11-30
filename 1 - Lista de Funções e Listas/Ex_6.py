# 6 - Sistema de Alerta de Manutenção de Frota: Um ônibus transmite diariamente a
# quilometragem percorrida. Você receberá uma lista com esses trajetos diários e o limite
# de quilometragem para a revisão do motor.
# Instituto Federal de Mato Grosso do Sul
# Lista de Exercícios
# Retorno exigido: A quilometragem total acumulada, o dia (índice da lista) em
# que o limite foi ultrapassado, e um booleano (True ou False) indicando se o
# ônibus precisa ser recolhido imediatamente


def alerta(quiloDiaria, limite):
    total = sum(quiloDiaria)
    contador = 0
    dia = -1
    revisao = False

    for i in range(len(quiloDiaria)):
        contador += quiloDiaria[i]

        if contador > limite:
            dia = i
            revisao = True
            print("ônibus precisa ser recolhido imediatamente")
            break

    return total, dia, revisao




quiloDiaria = [200, 400, 300, 400]


print(alerta(quiloDiaria, 15000))