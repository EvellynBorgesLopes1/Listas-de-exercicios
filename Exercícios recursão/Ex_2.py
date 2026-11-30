# Exercício 2: Cálculo de Potência (a^b)

# Implemente uma função recursiva 'potencia(base, expoente)' para calcular a^b para expoentes inteiros >= 0 sem utilizar o operador de potência '**'.

def potencia(base, expoente):
    if expoente == 0:
        return 1

    return base * potencia(base, expoente - 1)


base = int(input("Digite a base: "))
expoente = int(input("Digite o expoente: "))

if expoente >= 0:
    print("Resultado:", potencia(base, expoente))
else:
    print("Expoente invalido")