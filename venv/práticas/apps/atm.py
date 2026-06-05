"""Simulador de ATM/Caixa eletrônico."""


class ATM:
    """Simulador de ATM com decomposição de cédulas."""
    
    CEDULAS_DISPONIVEIS = [100, 50, 20, 10, 5, 2]
    
    @staticmethod
    def validar_saque(valor: int) -> bool:
        """Valida se o valor do saque é permitido."""
        return valor > 1
    
    @staticmethod
    def processar_saque(valor: int) -> dict:
        """
        Processa o saque e retorna dicionário com cédulas entregues.
        
        Retorna: {'100': 2, '50': 1, ...} ou {'erro': 'mensagem'}
        """
        if not ATM.validar_saque(valor):
            return {'erro': 'Valor deve ser positivo e maior que R$1.'}
        
        cedulas_entregues = {}
        valor_restante = valor
        
        for cedula in ATM.CEDULAS_DISPONIVEIS:
            quantidade = valor_restante // cedula
            if quantidade > 0:
                cedulas_entregues[str(cedula)] = quantidade
                valor_restante = valor_restante % cedula
        
        if valor_restante == 1:
            cedulas_entregues['observacao'] = 'Faltando 1 real em moeda.'
        elif valor_restante == 0:
            cedulas_entregues['sucesso'] = True
        
        return cedulas_entregues
    
    @staticmethod
    def formatar_saque(cedulas_entregues: dict) -> str:
        """Formata a saída do saque para exibição."""
        if 'erro' in cedulas_entregues:
            return f"Erro: {cedulas_entregues['erro']}"
        
        linhas = ["Cédulas entregues:"]
        for cedula, quantidade in cedulas_entregues.items():
            if cedula not in ['sucesso', 'observacao']:
                linhas.append(f"{quantidade} de R${cedula}")
        
        if 'observacao' in cedulas_entregues:
            linhas.append(cedulas_entregues['observacao'])
        
        if cedulas_entregues.get('sucesso'):
            linhas.append("Saque efetuado com sucesso!")
        
        return "\n".join(linhas)


def main_atm_cli():
    """Interface CLI para o ATM."""
    while True:
        try:
            valor = int(input("Digite o valor do saque: "))
            resultado = ATM.processar_saque(valor)
            print(ATM.formatar_saque(resultado))
            
            continuar = input("Deseja fazer outro saque? (s/n): ").strip().lower()
            if continuar != 's':
                print("Obrigado por usar o ATM!")
                break
        except ValueError:
            print("Valor numérico inválido. Tente novamente.")


def main():
    """Função principal da aplicação."""
    main_atm_cli()


if __name__ == "__main__":
    main()
