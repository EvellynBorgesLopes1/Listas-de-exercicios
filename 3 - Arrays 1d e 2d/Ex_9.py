# 9 - Desenvolva um programa completo em Python nativo para controle de estoque de
# uma empresa. Utilize duas listas paralelas: `produtos` (strings) e `quantidades`
# (inteiros). Implemente um menu interativo dentro de um laço `while` com as opções: 1.
# Cadastrar Produto; 2. Listar Estoque; 3. Atualizar Quantidade; 4. Excluir Produto; 5.
# Sair. Garantir a integridade dos índices sincronizados entre as duas listas.

produtos = []
quantidades = []

opcao = 0

while opcao != 5:
    print("\n--- Controle de Estoque ---")
    print("1 - Cadastrar Produto")
    print("2 - Listar Estoque")
    print("3 - Atualizar Quantidade")
    print("4 - Excluir Produto")
    print("5 - Sair")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        nome = input("Nome do produto: ")

        if nome in produtos:
            print("Produto ja cadastrado")
        else:
            quantidade = int(input("Quantidade: "))

            if quantidade >= 0:
                produtos.append(nome)
                quantidades.append(quantidade)
                print("Produto cadastrado")
            else:
                print("Quantidade invalida")

    elif opcao == 2:
        if len(produtos) == 0:
            print("Estoque vazio")
        else:
            for i in range(len(produtos)):
                print(produtos[i], "-", quantidades[i])

    elif opcao == 3:
        nome = input("Qual produto deseja atualizar? ")

        if nome in produtos:
            indice = produtos.index(nome)
            quantidade = int(input("Nova quantidade: "))

            if quantidade >= 0:
                quantidades[indice] = quantidade
                print("Quantidade atualizada")
            else:
                print("Quantidade invalida")
        else:
            print("Produto nao encontrado")

    elif opcao == 4:
        nome = input("Qual produto deseja excluir? ")

        if nome in produtos:
            indice = produtos.index(nome)

            produtos.pop(indice)
            quantidades.pop(indice)

            print("Produto excluido")
        else:
            print("Produto nao encontrado")

    elif opcao == 5:
        print("Encerrando programa")

    else:
        print("Opcao invalida")