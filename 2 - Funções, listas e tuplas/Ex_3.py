# 3 - O sistema do caixa gera um recibo na forma de uma lista de tuplas (codigo_produto,
# quantidade, preco_unitario).
# Você deve multiplicar valores internos da tupla para criar dados novos (valor total do
# item), acumular um montante geral e guardar o registro do maior valor calculado.
# Retorno Exigido: O valor total da compra e uma tupla (codigo_produto,
# valor_total_do_item) representando exclusivamente o item que teve o maior custo
# absoluto na nota fiscal.
# Na Main: Monte uma lista de tuplas representando o "carrinho" de um cliente com 3 ou
# mais itens diferentes. Execute a função recebendo os retornos e imprima no terminal o
# valor total da nota fiscal (formatado com R$ e duas casas decimais) e os detalhes do
# produto que saiu mais caro na conta final.

def calcularCompra(carrinho):
    totalCompra = 0
    maiorValor = 0
    codigoMaior = None

    for codigo, quantidade, preco in carrinho:
        valorItem = quantidade * preco
        totalCompra += valorItem

        if valorItem > maiorValor:
            maiorValor = valorItem
            codigoMaior = codigo

    return totalCompra, (codigoMaior, maiorValor)

def main():
    carrinho = [
        (1, 2, 10.0),
        (2, 5, 8.0),
        (3, 1, 30.0)
    ]

    total, produto = calcularCompra(carrinho)

    print(f"Total da compra: R$ {total:.2f}")
    print("Codigo do produto mais caro:", produto[0])
    print(f"Valor do produto: R$ {produto[1]:.2f}")

main()