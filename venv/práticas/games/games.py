"""Jogos educacionais."""
import random
import os


class PedraPapelTesoura:
    """Simulador do jogo Pedra-Papel-Tesoura."""
    
    ESCOLHAS = ["pedra", "papel", "tesoura"]
    
    def __init__(self):
        self.pontos_jogador = 0
        self.pontos_computador = 0
    
    def jogar_rodada(self, escolha_jogador: str) -> tuple:
        """
        Joga uma rodada.
        
        Retorna: (resultado, escolha_computador)
        Resultado: 'vitoria' | 'derrota' | 'empate'
        """
        escolha_computador = random.choice(self.ESCOLHAS)
        escolha_jogador = escolha_jogador.lower()
        
        if escolha_jogador == escolha_computador:
            return 'empate', escolha_computador
        
        if escolha_jogador == "pedra" and escolha_computador == "tesoura":
            self.pontos_jogador += 1
            return 'vitoria', escolha_computador
        elif escolha_jogador == "papel" and escolha_computador == "pedra":
            self.pontos_jogador += 1
            return 'vitoria', escolha_computador
        elif escolha_jogador == "tesoura" and escolha_computador == "papel":
            self.pontos_jogador += 1
            return 'vitoria', escolha_computador
        else:
            self.pontos_computador += 1
            return 'derrota', escolha_computador
    
    def obter_placar(self) -> dict:
        """Retorna o placar atual."""
        return {
            'jogador': self.pontos_jogador,
            'computador': self.pontos_computador
        }


class AdivinhacaoNumero:
    """Jogo de adivinhação de número secreto."""
    
    def __init__(self, limite_superior: int = 100, tentativas_max: int = 10):
        self.numero_secreto = random.randint(1, limite_superior)
        self.limite_superior = limite_superior
        self.tentativas_restantes = tentativas_max
        self.tentativas_max = tentativas_max
        self.historico_tentativas = []
    
    def adivinhar(self, palpite: int) -> str:
        """
        Processa um palpite.
        
        Retorna: 'acertou' | 'baixo' | 'alto' | 'erro'
        """
        self.tentativas_restantes -= 1
        
        if not 1 <= palpite <= self.limite_superior:
            return f'erro: número deve estar entre 1 e {self.limite_superior}'
        
        self.historico_tentativas.append(palpite)
        
        if palpite == self.numero_secreto:
            return 'acertou'
        elif palpite < self.numero_secreto:
            return 'baixo'
        else:
            return 'alto'
    
    def game_over(self) -> bool:
        """Verifica se o jogo acabou."""
        return self.tentativas_restantes <= 0
    
    def obter_status(self) -> dict:
        """Retorna o status do jogo."""
        return {
            'tentativas_restantes': self.tentativas_restantes,
            'historico': self.historico_tentativas,
            'numero_secreto': self.numero_secreto
        }


def main_rps_cli():
    """Interface CLI para Pedra-Papel-Tesoura."""
    jogo = PedraPapelTesoura()
    
    print("=== Pedra, Papel e Tesoura ===")
    
    while True:
        os.system('cls')
        placar = jogo.obter_placar()
        print(f"Placar - Você: {placar['jogador']} | Computador: {placar['computador']}\n")
        
        escolha = input("Escolha: pedra, papel ou tesoura (ou 'sair'): ").strip().lower()
        
        if escolha == 'sair':
            print("Até logo!")
            break
        
        if escolha not in jogo.ESCOLHAS:
            print("Escolha inválida! Tente novamente!")
            input("Pressione Enter...")
            continue
        
        resultado, escolha_pc = jogo.jogar_rodada(escolha)
        print(f"\nVocê escolheu: {escolha}")
        print(f"Computador escolheu: {escolha_pc}")
        
        if resultado == 'vitoria':
            print("Você venceu! 🎉")
        elif resultado == 'derrota':
            print("Computador venceu! 💻")
        else:
            print("Empate! 🤝")
        
        input("Pressione Enter para jogar novamente...")


def main_guess_cli():
    """Interface CLI para jogo de adivinhação."""
    jogo = AdivinhacaoNumero()
    
    print("=== Adivinhe o Número Secreto ===")
    print(f"Pensei em um número entre 1 e {jogo.limite_superior}.")
    print(f"Você tem {jogo.tentativas_max} tentativas.\n")
    
    while not jogo.game_over():
        try:
            status = jogo.obter_status()
            print(f"Tentativas restantes: {status['tentativas_restantes']}")
            
            palpite = int(input("Tente adivinhar o número: "))
            resultado = jogo.adivinhar(palpite)
            
            if resultado.startswith('erro'):
                print(resultado)
            elif resultado == 'acertou':
                print(f"🎉 Parabéns! Você acertou o número {jogo.numero_secreto}!")
                break
            elif resultado == 'baixo':
                print("Muito baixo! Tente um número maior.")
            else:  # alto
                print("Muito alto! Tente um número menor.")
        
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
    
    if jogo.game_over() and jogo.obter_status()['numero_secreto'] != jogo.historico_tentativas[-1]:
        print(f"\n😞 Você perdeu! O número era {jogo.numero_secreto}.")


def main():
    """Menu principal de jogos."""
    while True:
        print("\n=== Jogos Educacionais ===")
        print("1. Pedra, Papel e Tesoura")
        print("2. Adivinhe o Número")
        print("3. Sair")
        
        escolha = input("Escolha um jogo: ").strip()
        
        if escolha == '1':
            main_rps_cli()
        elif escolha == '2':
            main_guess_cli()
        elif escolha == '3':
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
