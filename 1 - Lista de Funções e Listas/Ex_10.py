# 10 - Decodificador de Sinais de Satélite: Um satélite envia pacotes de dados como uma
# lista de bits (0s e 1s). Um pacote de informação válido é sempre sinalizado pelo padrão exato de um 1 seguido imediatamente por dois 0s.
# Retorno exigido: O número total de pacotes válidos detectados e uma lista de
# índices marcando onde cada pacote válido começa.

def decodificador(bits):
    total = 0
    indices = []

    for i in range(len(bits) - 2):
        if bits[i:i+3] == [1, 0, 0]:
            total += 1
            indices.append(i)

    return total, indices


bits = [1, 0, 0, 1, 1, 0, 0, 1]

print(decodificador(bits))