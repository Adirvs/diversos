"""Validadores e conversores reutilizáveis."""


def contador_de_caracteres(palavra: str) -> int:
    """Retorna a quantidade de caracteres em uma palavra."""
    return len(palavra)


def contar_vogais(texto: str) -> int:
    """Conta o número de vogais em um texto."""
    vogais = "aeiouáéíóúãâêîôû"
    quantidade = 0
    for i in texto.lower():
        if i in vogais:
            quantidade += 1
    return quantidade


def identificador_de_palavras_longas(texto: list) -> tuple:
    """Identifica palavras com mais de 10 caracteres."""
    quantidade = 0
    palavras_longas = []
    for palavra in texto:
        if len(palavra) > 10:
            palavras_longas.append(palavra)
            quantidade += 1
    return palavras_longas, quantidade


def validar_cpf(cpf: str) -> str:
    """Valida o formato básico de um CPF."""
    if not cpf.isdigit():
        return "Erro: o CPF deve conter apenas números."
    if len(cpf) != 11:
        return "Erro: o CPF deve ter exatamente 11 dígitos."
    return "CPF válido."


def conversor_de_telefone(lista_de_telefone: list) -> list:
    """Converte lista de strings de telefone para inteiros."""
    return [int(telefone) for telefone in lista_de_telefone]


def verificar_conversao(lista: list) -> str:
    """Verifica se todos os elementos da lista são inteiros."""
    for secret_num in lista:
        if not isinstance(secret_num, int):
            return "Erro na conversão."
    return "Todos os números foram convertidos corretamente!"


def validar_entrada_numerico(entrada: str) -> tuple:
    """Tenta converter entrada para float, retorna (sucesso, valor)."""
    try:
        valor = float(entrada)
        return True, valor
    except ValueError:
        return False, None
