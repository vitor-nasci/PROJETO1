from produtos import Produto
from carrinho import Carrinho


def mostrar_menu():
    print("\n=== SISTEMA DE CARRINHO ===")
    print("1 - Adicionar produto")
    print("2 - Remover produto")
    print("3 - Ver carrinho")
    print("4 - Aplicar desconto")
    print("5 - Finalizar compra (nota fiscal)")
    print("0 - Sair")


def main():

    carrinho = Carrinho()

    while True:

        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do produto: ")
            preco = float(input("Preço do produto: "))

            produto = Produto(nome, preco)
            carrinho.adicionar_produto(produto)

            print("Produto adicionado ao carrinho!")

        elif opcao == "2":
            nome = input("Nome do produto para remover: ")

            if carrinho.remover_produto(nome):
                print("Produto removido.")
            else:
                print("Produto não encontrado.")

        elif opcao == "3":
            print("\nProdutos no carrinho:")
            carrinho.listar_produtos()

        elif opcao == "4":
            desconto = float(input("Digite o desconto (%): "))
            carrinho.aplicar_desconto(desconto)
            print("Desconto aplicado.")

        elif opcao == "5":
            carrinho.gerar_nota_fiscal()

        elif opcao == "0":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()