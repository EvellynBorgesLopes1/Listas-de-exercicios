# Exercício 4: Algoritmo de Euclides (MDC)

# Implemente de forma recursiva o algoritmo de Euclides para calcular o Maior Divisor Comum (MDC) entre dois números inteiros positivos 'a' e 'b'.

def mdc(a, b):
    if b == 0:
        return a

    return mdc(b, a % b)


a = int(input("Digite o primeiro numero: "))
b = int(input("Digite o segundo numero: "))

print("MDC:", mdc(a, b))