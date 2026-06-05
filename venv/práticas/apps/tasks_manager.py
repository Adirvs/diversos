"""Gerenciador de tarefas (task manager app)."""
import os


class TaskManager:
    """Gerencia uma lista de tarefas com operações CRUD."""
    
    def __init__(self):
        self.tarefas = []
    
    def adicionar(self, tarefa: str) -> bool:
        """Adiciona uma tarefa à lista."""
        if tarefa.strip():
            self.tarefas.append(tarefa)
            return True
        return False
    
    def listar(self) -> list:
        """Retorna a lista de tarefas."""
        return self.tarefas
    
    def remover(self, indice: int) -> bool:
        """Remove uma tarefa pelo índice (1-based)."""
        try:
            if 1 <= indice <= len(self.tarefas):
                self.tarefas.pop(indice - 1)
                return True
        except IndexError:
            pass
        return False
    
    def obter(self, indice: int) -> str:
        """Obtém uma tarefa pelo índice (1-based)."""
        try:
            if 1 <= indice <= len(self.tarefas):
                return self.tarefas[indice - 1]
        except IndexError:
            pass
        return None
    
    def total(self) -> int:
        """Retorna o número total de tarefas."""
        return len(self.tarefas)


# Instância global (será substituída por persistência em produção)
gerenciador = TaskManager()


def menu():
    """Exibe o menu principal."""
    os.system('cls')
    print("--- Gerenciador de tarefas ---")
    print("1. Adicionar tarefa")
    print("2. Visualizar tarefas")
    print("3. Remover tarefa")
    print("4. Sair")


def adicionar_tarefa_cli():
    """Interface CLI para adicionar tarefa."""
    os.system('cls')
    tarefa = input("Digite a tarefa: ")
    if gerenciador.adicionar(tarefa):
        print("Tarefa adicionada!")
    else:
        print("Erro: tarefa vazia.")
    input("Pressione 'Enter' para voltar ao menu principal. ")


def visualizar_tarefas_cli():
    """Interface CLI para visualizar tarefas."""
    os.system('cls')
    print("Tarefas:")
    tarefas = gerenciador.listar()
    if tarefas:
        for i, tarefa in enumerate(tarefas, 1):
            print(f"{i}. {tarefa}")
    else:
        print("Nenhuma tarefa listada.")
    input("Pressione 'Enter' para voltar ao menu principal. ")


def remover_tarefa_cli():
    """Interface CLI para remover tarefa."""
    try:
        indice = int(input("Digite o número da tarefa a ser removida: "))
        tarefa_removida = gerenciador.obter(indice)
        if tarefa_removida:
            gerenciador.remover(indice)
            print(f"Tarefa '{tarefa_removida}' removida.")
        else:
            print("Erro: tarefa não encontrada.")
    except ValueError:
        print("Erro: entrada inválida! Digite um número.")
    input("Pressione 'Enter' para voltar ao menu principal. ")


def escolher():
    """Processa a escolha do menu."""
    try:
        escolha = int(input("Escolha uma opção: "))
        match escolha:
            case 1:
                adicionar_tarefa_cli()
                menu()
                escolher()
            case 2:
                visualizar_tarefas_cli()
                menu()
                escolher()
            case 3:
                remover_tarefa_cli()
                menu()
                escolher()
            case 4:
                sair()
            case _:
                print("Opção inválida. Escolha entre 1 e 4.")
                escolher()
    except ValueError:
        print("Escolha inválida. Escolha uma opção entre 1 e 4")
        menu()
        escolher()


def sair():
    """Encerra a aplicação."""
    os.system('cls')
    print("Saindo do gerenciador de tarefas. Até mais!")


def main():
    """Função principal da aplicação."""
    menu()
    escolher()


if __name__ == "__main__":
    main()
