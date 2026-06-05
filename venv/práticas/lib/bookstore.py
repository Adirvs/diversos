"""Biblioteca de estoque e catálogo de livraria."""


class Livro:
    """Representa um livro no estoque."""
    
    def __init__(self, nome: str, estoque: int):
        self.nome = nome
        self.estoque = estoque
    
    def disponivel(self) -> bool:
        """Verifica se o livro está em estoque."""
        return self.estoque > 0
    
    def __repr__(self):
        return f"Livro('{self.nome}', {self.estoque})"


class EstoqueLibraria:
    """Gerencia o estoque de livros."""
    
    def __init__(self):
        self.livros = [
            Livro("1984", 5),
            Livro("Dom Casmurro", 0),
            Livro("O Pequeno Príncipe", 3),
            Livro("O Hobbit", 0),
            Livro("Orgulho e Preconceito", 2)
        ]
    
    def listar_disponiveis(self) -> list:
        """Retorna apenas livros disponíveis."""
        return [livro for livro in self.livros if livro.disponivel()]
    
    def listar_todos(self) -> list:
        """Retorna todos os livros."""
        return self.livros
    
    def buscar_livro(self, nome: str) -> 'Livro':
        """Busca um livro pelo nome."""
        for livro in self.livros:
            if livro.nome.lower() == nome.lower():
                return livro
        return None
    
    def adicionar_livro(self, nome: str, quantidade: int) -> bool:
        """Adiciona um novo livro ao estoque."""
        if self.buscar_livro(nome) is None:
            self.livros.append(Livro(nome, quantidade))
            return True
        return False
    
    def atualizar_estoque(self, nome: str, quantidade: int) -> bool:
        """Atualiza a quantidade de um livro."""
        livro = self.buscar_livro(nome)
        if livro:
            livro.estoque = quantidade
            return True
        return False


def filtragem_de_livros(estoque: EstoqueLibraria) -> None:
    """Exibe apenas livros disponíveis."""
    print("Livros disponíveis:")
    for livro in estoque.listar_disponiveis():
        print(f"  - {livro.nome} (Estoque: {livro.estoque})")


def main():
    """Função de exemplo."""
    estoque = EstoqueLibraria()
    filtragem_de_livros(estoque)


if __name__ == "__main__":
    main()
