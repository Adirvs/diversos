"""App de lista de compras e verificação de estoque."""


class ListaDeCompras:
    """Gerencia uma lista de compras com verificação de estoque."""
    
    def __init__(self, itens_em_estoque: list = None):
        self.lista_de_compras = []
        self.armazenamento = itens_em_estoque or [
            "pão", "papel higiênico", "alho", "água", "feijão",
            "máquina de lavar", "arroz"
        ]
    
    def item_em_estoque(self, item: str) -> bool:
        """Verifica se um item está no estoque."""
        return item.lower() in [i.lower() for i in self.armazenamento]
    
    def item_na_lista(self, item: str) -> bool:
        """Verifica se um item está na lista de compras."""
        return item.lower() in [i.lower() for i in self.lista_de_compras]
    
    def adicionar_item(self, item: str) -> bool:
        """Adiciona item à lista de compras."""
        if item.strip() and not self.item_na_lista(item):
            self.lista_de_compras.append(item)
            return True
        return False
    
    def verificar_item(self, item: str) -> str:
        """
        Verifica status de um item.
        
        Retorna: 'estoque' | 'lista' | 'faltando'
        """
        if self.item_em_estoque(item):
            return 'estoque'
        elif self.item_na_lista(item):
            return 'lista'
        else:
            return 'faltando'
    
    def listar_compras(self) -> list:
        """Retorna a lista de compras atual."""
        return self.lista_de_compras
    
    def limpar_lista(self):
        """Limpa a lista de compras."""
        self.lista_de_compras.clear()


def main_shopping_cli():
    """Interface CLI para lista de compras."""
    gerenciador = ListaDeCompras()
    
    while True:
        item = input("Digite o item que deseja verificar: ").strip()
        
        status = gerenciador.verificar_item(item)
        
        if status == 'estoque':
            print(f"{item} já está em seu armazenamento.")
        elif status == 'lista':
            print(f"Não se preocupe,\n{item} já está em sua lista de compras.")
        else:  # faltando
            print(f"{item} está em falta.")
            add = input("Deseja adicioná-lo à lista de compras? (s/n) ").strip().lower()
            if add == 's':
                if gerenciador.adicionar_item(item):
                    print(f"{item} foi adicionado com sucesso.")
                    print(f"Lista atual: {gerenciador.listar_compras()}")
        
        request = input("Deseja continuar a verificação? (s/n) ").strip().lower()
        if request == 'n':
            print(f"Lista final: {gerenciador.listar_compras()}")
            break


def main():
    """Função principal da aplicação."""
    main_shopping_cli()


if __name__ == "__main__":
    main()
