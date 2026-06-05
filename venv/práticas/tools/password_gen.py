"""Gerador de senhas seguras."""
import random


class GeradorSenha:
    """Gera senhas seguras com combinação de caracteres."""
    
    MAIUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    MINUSCULAS = "abcdefghijklmnopqrstuvwxyz"
    DIGITOS = "0123456789"
    ESPECIAIS = "!@#$%&*"
    
    @staticmethod
    def gerar_senha(comprimento: int = 12) -> str:
        """
        Gera uma senha segura com pelo menos um caractere de cada tipo.
        
        Args:
            comprimento: tamanho mínimo da senha (padrão 12)
        
        Returns:
            Senha aleatória
        """
        senha = [
            random.choice(GeradorSenha.MAIUSCULAS),
            random.choice(GeradorSenha.MINUSCULAS),
            random.choice(GeradorSenha.DIGITOS),
            random.choice(GeradorSenha.ESPECIAIS)
        ]
        
        # Completa até o comprimento desejado
        todos_caracteres = (
            GeradorSenha.MAIUSCULAS + 
            GeradorSenha.MINUSCULAS + 
            GeradorSenha.DIGITOS + 
            GeradorSenha.ESPECIAIS
        )
        senha.extend(random.choices(todos_caracteres, k=max(0, comprimento - 4)))
        
        # Embaralha para evitar padrão
        random.shuffle(senha)
        return ''.join(senha)
    
    @staticmethod
    def validar_forca(senha: str) -> tuple:
        """
        Valida a força de uma senha.
        
        Retorna: (forca, mensagem)
        Força: 'fraca' | 'media' | 'forte'
        """
        tem_maiuscula = any(c.isupper() for c in senha)
        tem_minuscula = any(c.islower() for c in senha)
        tem_digito = any(c.isdigit() for c in senha)
        tem_especial = any(c in GeradorSenha.ESPECIAIS for c in senha)
        
        criterios = sum([tem_maiuscula, tem_minuscula, tem_digito, tem_especial])
        
        if len(senha) < 8 or criterios < 3:
            return 'fraca', "Senha muito fraca. Use maiúsculas, minúsculas, dígitos e caracteres especiais."
        elif len(senha) < 12 or criterios < 4:
            return 'media', "Senha média. Considere aumentar o comprimento ou adicionar mais tipos de caracteres."
        else:
            return 'forte', "Senha forte!"


def main_password_cli():
    """Interface CLI para gerar senhas."""
    while True:
        print("\n--- Gerador de Senhas ---")
        print("1. Gerar nova senha (12 caracteres)")
        print("2. Gerar senha customizada")
        print("3. Validar uma senha")
        print("4. Sair")
        
        escolha = input("Escolha uma opção: ").strip()
        
        if escolha == '1':
            senha = GeradorSenha.gerar_senha()
            print(f"Senha gerada: {senha}")
        
        elif escolha == '2':
            try:
                comprimento = int(input("Digite o comprimento desejado: "))
                if comprimento >= 4:
                    senha = GeradorSenha.gerar_senha(comprimento)
                    print(f"Senha gerada: {senha}")
                else:
                    print("Comprimento mínimo é 4.")
            except ValueError:
                print("Entrada inválida.")
        
        elif escolha == '3':
            senha = input("Digite a senha a validar: ")
            forca, msg = GeradorSenha.validar_forca(senha)
            print(f"Força: {forca} - {msg}")
        
        elif escolha == '4':
            print("Até logo!")
            break
        
        else:
            print("Opção inválida.")


def main():
    """Função principal da aplicação."""
    main_password_cli()


if __name__ == "__main__":
    main()
