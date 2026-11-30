# 8 – Elabore um relatório sobre a utilização da biblioteca Pandas, apresentando exemplos
# práticos e suas principais funções para a manipulação de dados. O relatório deve conter
# exemplos de aplicação acompanhados de breves explicações.

# Biblioteca Pandas
# Pandas é uma biblioteca do Python que facilita o trabalho com dados. Com ela podemos ler arquivos, criar tabelas, filtrar informações e realizar cálculos de forma mais simples.

# Exemplo de criação de uma tabela:

import pandas as pd

dados = {
        "nome": ["Pedro", "Maria", "Lucas"],    
        "nota": [7, 9, 6]
}

df = pd.DataFrame(dados)
print(df)
print(df["nota"].mean())



# Nesse exemplo, criamos uma tabela com nomes e notas de alunos e calculamos a média das notas.

# Exemplo de manipulação de arquivos:
import pandas as pd

df = pd.read_csv("produtos.csv")

print(df.head())
print(df["preco"].mean())

df.to_csv("relatorio.csv", index=False)



# Nesse exemplo, lemos um arquivo CSV, mostramos seus primeiros registros, calculamos a média dos preços e salvamos os dados em outro arquivo.

# Principais funções:
# Função	O que faz
# DataFrame()	Cria uma tabela
# read_csv()	Lê um CSV
# read_excel()	Lê uma planilha
# head()	Mostra os primeiros registros
# mean()	Calcula a média
# sum()	Soma os valores
# dropna()	Remove registros com dados ausentes
# to_csv()	Salva um CSV

# Conclusão: Pandas ajuda a trabalhar com grandes quantidades de dados sem precisar escrever muitos laços e cálculos manualmente, tornando o desenvolvimento mais simples.
