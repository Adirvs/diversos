class Livro():
    catalogo = []
    def __init__(self, titulo, autor, ano_publicacao):
        self._titulo = titulo
        self._autor = autor
        self._ano_publicacao = ano_publicacao
        self._disponivel = True
        Livro.catalogo.append(self)
    
    def __str__(self):
        return f'Livro: {self._titulo.ljust(25)} - {self._autor} ({self._ano_publicacao})'
    
    def __repr__(self):
        return f'{self._titulo} - {self._autor} ({self._ano_publicacao})'
    
    def emprestar(self):
        self._disponivel = not self._disponivel
    
    @staticmethod
    def verificar_disponibilidade(ano):
        return [livro for livro in Livro.catalogo if livro._ano_publicacao == ano]