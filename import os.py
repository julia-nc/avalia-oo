import os

# ETAPA 1: CRIAR AS CLASSES DE PRODUTO (HERANÇA)

class Produto:
    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        # Um método base que pode ser sobrescrito (Polimorfismo)
        return f"Produto: {self.nome} | Preço: R${self.preco:.2f}"


class Eletronico(Produto):
    def __init__(self, nome: str, preco: float, garantia_meses: int):
        super().__init__(nome, preco)
        self.garantia_meses = garantia_meses

    def __str__(self):
        # Sobrescreve o método __str__ da classe mãe (Polimorfismo)
        return (f"Eletrônico: {self.nome} | Preço: R${self.preco:.2f} | "
                f"Garantia: {self.garantia_meses} meses")


class Comida(Produto):
    def __init__(self, nome: str, preco: float, data_validade: str):
        super().__init__(nome, preco)
        self.data_validade = data_validade

    def __str__(self):
        # Sobrescreve o método __str__ da classe mãe (Polimorfismo)
        return (f"Comida: {self.nome} | Preço: R${self.preco:.2f} | "
                f"Validade: {self.data_validade}")


# ETAPA 2: CRIAR UMA EXCEÇÃO PERSONALIZADA
class ProductNotFoundError(Exception):
    def __init__(self, product_name: str):
        self.message = f"Erro: O produto '{product_name}' não foi encontrado."
        super().__init__(self.message)


# ETAPA 3: CRIAR A CLASSE DE INVENTÁRIO (COMPOSIÇÃO E COLEÇÕES)
class Inventario:
    """
    Classe para gerenciar o inventário de produtos.
    Usa Composição, pois "tem um" conjunto de produtos.
    Usa Encapsulamento ao manter a lista de produtos privada.
    """
    def __init__(self):
        self.__produtos = []  # Atributo privado

    def add_product(self, produto: Produto):
        """Adiciona um objeto Produto à lista de inventário."""
        if isinstance(produto, Produto):
            self.__produtos.append(produto)
            print(f"\nProduto '{produto.nome}' adicionado com sucesso!")
        else:
            print("\nErro: Objeto inválido. Apenas produtos podem ser adicionados.")

    def get_product(self, product_name: str) -> Produto:
        """Busca e retorna um objeto Produto pelo nome."""
        for produto in self.__produtos:
            if produto.nome.lower() == product_name.lower():
                return produto
        raise ProductNotFoundError(product_name)

    def remove_product(self, product_name: str):
        """Remove um produto do inventário pelo nome."""
        produto_para_remover = self.get_product(product_name)
        self.__produtos.remove(produto_para_remover)
        print(f"\nProduto '{product_name}' removido com sucesso!")

    def list_products(self):
        """Lista todos os produtos no inventário."""
        if not self.__produtos:
            print("O inventário está vazio.")
        else:
            for produto in self.__produtos:
                print(produto)  # Polimorfismo → chama __str__ certo


# ETAPA 4: IMPLEMENTAR O TRATAMENTO DE ERROS E O CÓDIGO PRINCIPAL
def main():
    """Função principal que executa o menu interativo do sistema."""
    inventario = Inventario()
    
    # Produtos iniciais
    inventario.add_product(Eletronico("Smart TV 55'", 3500.00, 12))
    inventario.add_product(Comida("Chocolate Amargo 70%", 8.50, "20/12/2026"))

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=============================")
        print("=== Sistema de Inventário ===")
        print("=============================")
        print("\n1. Adicionar Produto")
        print("2. Remover Produto")
        print("3. Listar Todos os Produtos")
        print("4. Sair do Programa")

        opcao = input("\nEscolha uma opção: ")

        if opcao == '1':
            os.system('cls' if os.name == 'nt' else 'clear')
            print("--- Adicionar Novo Produto ---")
            try:
                tipo = input("Tipo do produto (1-Eletrônico / 2-Comida): ")
                nome = input("Nome do produto: ")
                preco = float(input("Preço do produto: "))

                if tipo == '1':
                    garantia = int(input("Meses de garantia: "))
                    novo_produto = Eletronico(nome, preco, garantia)
                elif tipo == '2':
                    validade = input("Data de validade (DD/MM/AAAA): ")
                    novo_produto = Comida(nome, preco, validade)
                else:
                    print("\nTipo de produto inválido.")
                    input("\nPressione Enter para voltar ao menu...")
                    continue
                
                inventario.add_product(novo_produto)

            except ValueError:
                print("\nErro: Preço ou garantia devem ser números válidos.")
            except Exception as e:
                print(f"\nOcorreu um erro inesperado: {e}")
            
            input("\nPressione Enter para voltar ao menu...")

        elif opcao == '2':
            os.system('cls' if os.name == 'nt' else 'clear')
            print("--- Remover Produto ---")
            nome = input("Digite o nome do produto a ser removido: ")
            try:
                inventario.remove_product(nome)
            except ProductNotFoundError as e:
                print(f"\n{e}")
            
            input("\nPressione Enter para voltar ao menu...")

        elif opcao == '3':
            os.system('cls' if os.name == 'nt' else 'clear')
            print("--- Lista de Produtos no Inventário ---")
            inventario.list_products()
            input("\nPressione Enter para voltar ao menu...")

        elif opcao == '4':
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Obrigado por usar o sistema FastStock!")
            print("Finalizando...")
            break

        else:
            print("\nOpção inválida. Tente novamente.")
            input("\nPressione Enter para voltar ao menu...")


if __name__ == "__main__":
    main()
