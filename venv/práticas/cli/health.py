"""Ferramentas CLI para saúde e bem-estar."""


def calculo_do_imc(peso: float, altura: float) -> tuple:
    """
    Calcula o IMC e retorna (imc, categoria).
    
    Args:
        peso: em kg
        altura: em metros
    """
    imc = peso / (altura ** 2)
    
    if imc < 18.5:
        categoria = "Você está abaixo do peso."
    elif imc < 25:
        categoria = "Seu peso está normal."
    else:
        categoria = "Você está acima do peso."
    
    return imc, categoria


def calculo_de_media(nota1: float, nota2: float, nota3: float) -> tuple:
    """
    Calcula a média de 3 notas e retorna (media, status).
    
    Status pode ser 'Reprovado', 'Recuperação' ou 'Aprovado'.
    """
    media = (nota1 + nota2 + nota3) / 3
    
    if media < 5:
        status = "O aluno foi reprovado."
    elif media < 7:
        status = "O aluno está de recuperação."
    else:
        status = "O aluno foi aprovado!"
    
    return media, status


def main_imc_cli():
    """Interface CLI para cálculo de IMC."""
    peso = float(input("Digite seu peso (kg): "))
    altura = float(input("Digite sua altura (m): "))
    
    imc, categoria = calculo_do_imc(peso, altura)
    print(f"Seu IMC é: {imc:.2f}")
    print(categoria)


def main_media_cli():
    """Interface CLI para cálculo de média."""
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    
    media, status = calculo_de_media(nota1, nota2, nota3)
    print(f"Média: {media:.2f}")
    print(status)
