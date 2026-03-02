class Carrinho:

    def __init__(self):
        self.produtos = []
        self.desconto = 0

    def adicionar_produto(self, produto):
        self.produtos.append(produto)

    def remover_produto(self, nome_produto):
        for produto in self.produtos:
            if produto.nome.lower() == nome_produto.lower():
                self.produtos.remove(produto)
                return True
        return False

    def listar_produtos(self):
        if not self.produtos:
            print("Carrinho vazio.")
            return

        for i, produto in enumerate(self.produtos, start=1):
            print(f"{i}. {produto}")

    def calcular_total(self):
        total = sum(produto.preco for produto in self.produtos)
        total -= total * (self.desconto / 100)
        return total

    def aplicar_desconto(self, porcentagem):
        self.desconto = porcentagem

    def gerar_nota_fiscal(self):

        print("\n===== NOTA FISCAL =====")

        subtotal = sum(produto.preco for produto in self.produtos)

        for produto in self.produtos:
            print(f"{produto.nome} - R$ {produto.preco:.2f}")

        desconto_valor = subtotal * (self.desconto / 100)
        total = subtotal - desconto_valor

        print("-----------------------")
        print(f"Subtotal: R$ {subtotal:.2f}")
        print(f"Desconto: R$ {desconto_valor:.2f}")
        print(f"TOTAL: R$ {total:.2f}")
        print("=======================\n")