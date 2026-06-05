"""App para cadastro de voluntários."""


class CadastroVoluntarios:
    """Gerencia registro de voluntários."""
    
    def __init__(self):
        self.voluntarios = []
    
    def adicionar_voluntario(self, nome: str) -> bool:
        """Adiciona um voluntário à lista."""
        if nome.strip() and nome not in self.voluntarios:
            self.voluntarios.append(nome)
            return True
        return False
    
    def listar_voluntarios(self) -> list:
        """Retorna a lista de voluntários."""
        return self.voluntarios
    
    def remover_voluntario(self, nome: str) -> bool:
        """Remove um voluntário da lista."""
        if nome in self.voluntarios:
            self.voluntarios.remove(nome)
            return True
        return False
    
    def total_voluntarios(self) -> int:
        """Retorna o número total de voluntários."""
        return len(self.voluntarios)


def main_volunteers_cli():
    """Interface CLI para cadastro de voluntários."""
    cadastro = CadastroVoluntarios()
    
    print("---Lista de Voluntários---")
    while True:
        nome = input("Digite o nome do voluntário (ou 'sair' para encerrar): ").strip()
        if nome.lower() == 'sair':
            print("Encerrando a lista")
            break
        
        if cadastro.adicionar_voluntario(nome):
            print(f"O nome {nome} foi adicionado à lista com sucesso!")
        else:
            print(f"Erro: {nome} já está na lista ou é inválido.")
    
    print("\nVoluntários registrados:")
    for voluntario in cadastro.listar_voluntarios():
        print(f"  - {voluntario}")
    print(f"Total: {cadastro.total_voluntarios()}")


def main():
    """Função principal da aplicação."""
    main_volunteers_cli()


if __name__ == "__main__":
    main()
