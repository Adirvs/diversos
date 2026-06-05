"""Ferramentas CLI para finanças e orçamento."""


def controle_orcamento(total_despesas: float, limite_despesas: float = 3000) -> tuple:
    """
    Verifica se despesas estão dentro do orçamento.
    
    Retorna (dentro_do_orcamento, mensagem, restante).
    """
    if total_despesas > limite_despesas:
        return False, "Atenção! Você ultrapassou o limite do orçamento", 0
    else:
        restante = limite_despesas - total_despesas
        return True, "Parabéns! Seus gastos estão dentro do orçamento.", restante


def aprovacao_emprestimo(renda_mensal: float, parcela: float) -> str:
    """
    Aprova ou nega empréstimo baseado em renda e parcela.
    
    Regra: renda > R$2000 e parcela <= 30% da renda.
    """
    if renda_mensal > 2000 and parcela <= 0.3 * renda_mensal:
        return "Empréstimo autorizado."
    elif renda_mensal <= 2000:
        return "Empréstimo negado: renda insuficiente."
    else:
        return "Empréstimo negado: parcela acima de 30% da renda"


def calculo_pedagio(distancia_km: int) -> str:
    """Calcula o valor do pedágio baseado na distância."""
    if distancia_km <= 100:
        return "Valor do pedágio: R$10,00"
    elif distancia_km <= 200:
        return "Valor do pedágio: R$20,00"
    else:
        return "Valor do pedágio: R$30,00"


def calcular_total_com_gorjeta(valor: float, porcentagem: float) -> tuple:
    """
    Calcula gorjeta e total a pagar.
    
    Retorna (gorjeta, total).
    """
    gorjeta = (porcentagem / 100) * valor
    total = valor + gorjeta
    return gorjeta, total


def main_orcamento_cli():
    """Interface CLI para controle de orçamento."""
    total_despesas = float(input("Digite o total de despesas do mês (R$): "))
    print(f"Você gastou um total de {total_despesas} reais.")
    
    dentro, msg, restante = controle_orcamento(total_despesas)
    print(msg)
    if dentro:
        print(f"Ainda sobraram {restante} reais para o próximo mês!")


def main_emprestimo_cli():
    """Interface CLI para aprovação de empréstimo."""
    renda_mensal = float(input("Digite o valor da sua renda mensal: "))
    parcela = float(input("Digite o valor da parcela desejada: "))
    
    resultado = aprovacao_emprestimo(renda_mensal, parcela)
    print(resultado)


def main_pedagio_cli():
    """Interface CLI para cálculo de pedágio."""
    distancia_km = int(input("Digite a distância percorrida (em km): "))
    resultado = calculo_pedagio(distancia_km)
    print(resultado)
