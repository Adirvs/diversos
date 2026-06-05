"""Ferramentas CLI para controle de tempo e acesso."""


def acesso_ao_escritorio(hora: int) -> str:
    """Verifica se acesso ao escritório é permitido (8h-18h)."""
    if 8 <= hora <= 18:
        return "Acesso autorizado."
    else:
        return "Acesso negado."


def alerta_temperatura(temperatura: float, limite: float = 25) -> str:
    """Verifica se temperatura está acima do limite."""
    if temperatura > limite:
        return "Alerta! Temperatura acima do limite permitido"
    else:
        return "Temperatura dentro do esperado."


def gerar_contagem_regressiva(inicio: int = 10) -> list:
    """Gera uma contagem regressiva com mensagens alternadas."""
    contagem = []
    for i in range(inicio, 0, -1):
        if i % 2 == 0:
            msg = f"Faltam apenas {i} segundos - Não perca essa oportunidade!"
        else:
            msg = f"A contagem continua: {i} segundos restantes."
        contagem.append(msg)
    contagem.append("Aproveite a promoção agora!")
    return contagem


def main_acesso_cli():
    """Interface CLI para controle de acesso."""
    try:
        hora = int(input("Digite a hora atual (formato 24h): "))
        resultado = acesso_ao_escritorio(hora)
        print(resultado)
    except ValueError:
        print("Formato inválido de hora.")


def main_temperatura_cli():
    """Interface CLI para alerta de temperatura."""
    while True:
        try:
            temp = int(input("Digite a temperatura atual: "))
            resultado = alerta_temperatura(temp)
            print(resultado)
            break
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
