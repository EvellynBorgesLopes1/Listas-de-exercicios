# 4 - Em um motor gráfico, os obstáculos circulares são uma lista de tuplas (pos_x, pos_y,
# raio). Você recebe também a tupla do jogador (jog_x, jog_y, jog_raio).
# A colisão ocorre se a distância entre os centros (use a soma das diferenças absolutas de
# X e Y como simplificação) for menor que a soma dos raios.
# Retorno Exigido: Um booleano True ou False indicando se o jogador colidiu com
# algum obstáculo e a quantidade exata de obstáculos com os quais ele está colidindo
# simultaneamente.
# Na Main: Defina uma lista com vários obstáculos espalhados pelo mapa e uma variável
# separada para as coordenadas do jogador, forçando uma posição onde ele encoste em
# pelo menos dois obstáculos ao mesmo tempo. Chame a função e exiba uma mensagem
# de status ("Impacto Detectado!" ou "Caminho Livre") e a quantidade de objetos
# atingidos.

def verificarColisao(obstaculos, jogador):
    colisao = False
    quantidade = 0

    jogX, jogY, jogRaio = jogador

    for posX, posY, raio in obstaculos:
        distancia = abs(jogX - posX) + abs(jogY - posY)

        if distancia < jogRaio + raio:
            colisao = True
            quantidade += 1

    return colisao, quantidade

def main():
    obstaculos = [
        (2, 3, 2),
        (4, 3, 2),
        (10, 8, 1),
        (15, 10, 2)
    ]

    jogador = (3, 3, 2)

    colisao, quantidade = verificarColisao(obstaculos, jogador)

    if colisao:
        print("Impacto Detectado!")
    else:
        print("Caminho Livre")

    print("Quantidade de objetos atingidos:", quantidade)


main()