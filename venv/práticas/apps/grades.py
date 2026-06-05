"""App para gerenciar notas de alunos."""


class GerenciadorNotas:
    """Gerencia notas de alunos com cálculo de média."""
    
    def __init__(self):
        self.notas = []
    
    def adicionar_nota(self, nota: float) -> bool:
        """Adiciona uma nota à lista."""
        if isinstance(nota, (int, float)) and 0 <= nota <= 10:
            self.notas.append(nota)
            return True
        return False
    
    def listar_notas(self) -> list:
        """Retorna a lista de notas ordenada."""
        return sorted(self.notas)
    
    def calcular_media(self) -> float:
        """Calcula a média das notas."""
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)
    
    def maior_nota(self) -> float:
        """Retorna a maior nota."""
        return max(self.notas) if self.notas else 0
    
    def menor_nota(self) -> float:
        """Retorna a menor nota."""
        return min(self.notas) if self.notas else 0


def main_grades_cli():
    """Interface CLI para gerenciar notas."""
    gerenciador = GerenciadorNotas()
    
    while True:
        try:
            nota = float(input("Digite sua nota (0-10): "))
            if gerenciador.adicionar_nota(nota):
                print(f"Sua nota ({nota}) foi adicionada com sucesso!")
            else:
                print("Erro: nota deve estar entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número.")
        
        request = input("Deseja adicionar outra nota? (s/n) ").strip().lower()
        if request == 'n':
            break
    
    request = input("Deseja visualizar a lista de notas? (s/n) ").strip().lower()
    if request == 's':
        notas_ordenadas = gerenciador.listar_notas()
        print(f"Notas ordenadas: {notas_ordenadas}")
        print(f"Média: {gerenciador.calcular_media():.2f}")
        print(f"Maior nota: {gerenciador.maior_nota()}")
        print(f"Menor nota: {gerenciador.menor_nota()}")


def main():
    """Função principal da aplicação."""
    main_grades_cli()


if __name__ == "__main__":
    main()
