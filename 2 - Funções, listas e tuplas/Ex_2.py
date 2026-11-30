# 2 - Um serviço de streaming tem seu catálogo representado por uma lista de tuplas
# (titulo_filme, ano_lancamento, genero, avaliacao_usuarios). Você também receberá
# como parâmetro um genero_alvo (string) e uma nota_corte (float).
# Você deve extrair dados com base em múltiplos parâmetros de entrada e encontrar o
# "menor valor" (mais antigo) dentro de um subconjunto específico.
# Retorno Exigido: Uma lista apenas com os títulos dos filmes que batem com o gênero
# alvo e possuem nota igual ou superior ao corte, e uma tupla com o (titulo_filme,
# ano_lancamento) do filme mais antigo dessa lista filtrada.
# Na Main: Construa uma lista estática com pelo menos 4 filmes misturando gêneros e
# notas. Defina variáveis para o seu gênero alvo e sua nota de corte. Invoque a função e
# imprima a lista final de filmes aprovados, seguida de uma mensagem informando qual é
# o filme mais antigo dentre os que foram filtrados.

def filtrarFilmes(filmes, generoAlvo, notaCorte):
    aprovados = []
    menorAno = None
    filmeAntigo = None

    for titulo, ano, genero, nota in filmes:
        if genero == generoAlvo and nota >= notaCorte:
            aprovados.append(titulo)

            if menorAno == None or ano < menorAno:
                menorAno = ano
                filmeAntigo = titulo

    return aprovados, (filmeAntigo, menorAno)

def main():
    filmes = [
        ("Matrix", 1999, "Acao", 9.0),
        ("Titanic", 1997, "Romance", 8.0),
        ("John Wick", 2014, "Acao", 8.5),
        ("Velozes e Furiosos", 2001, "Acao", 7.0)
    ]

    generoAlvo = "Acao"
    notaCorte = 8.0

    aprovados, antigo = filtrarFilmes(filmes, generoAlvo, notaCorte)

    print("Filmes aprovados:", aprovados)
    print("Filme mais antigo:", antigo)

main()