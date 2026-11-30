# 8 - Apuração de Urna Eletrônica: Recebemos uma lista gigantesca embaralhada
# contendo os IDs dos candidatos que receberam votos. O voto em branco é o ID 0. O
# sistema não sabe previamente quais são os IDs válidos.
# Retorno exigido: Uma estrutura em formato de lista de listas (ex: [[id,
# total_votos], ...]) resumindo a eleição, o ID do candidato vencedor e a
# porcentagem de votos em branco.


def urna(votos):
    contador = {}
    resultado = []
    vencedor = -1
    maiorVotos = 0

    for voto in votos:
        if voto in contador:
            contador[voto] += 1
        else:
            contador[voto] = 1

    for candidato in contador:
        resultado.append([candidato, contador[candidato]])

        if candidato != 0 and contador[candidato] > maiorVotos:
            maiorVotos = contador[candidato]
            vencedor = candidato

    branco = votos.count(0) / len(votos) *100

    return resultado, vencedor, branco



votos = [0,0,0,13,22,22,13,13]

print(urna(votos))