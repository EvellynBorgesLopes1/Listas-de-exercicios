# Exercício 3: Contagem Regressiva

# Crie uma função recursiva que receba um número inteiro N e imprima a contagem regressiva de N até 1.

def contagemRegressiva(n):
    if n <= 0:
        return

    print(n)

    contagemRegressiva(n - 1)


n = int(input("Digite um numero: "))

contagemRegressiva(n)