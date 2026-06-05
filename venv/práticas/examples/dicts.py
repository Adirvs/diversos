"""Exemplos e demonstrações de dicionários."""


def exemplo_dicionario_pessoa():
    """Demonstra operações básicas com dicionários."""
    pessoa = {'nome': 'Louis', 'idade': 23, 'cidade': 'Italva'}
    
    # Update
    pessoa.update({'nome': 'Adir'})
    pessoa['nome'] = 'Ricardo'
    print(f"Nome atualizado: {pessoa['nome']}")
    
    # Adicionar campo
    pessoa['profissao'] = 'eletricista'
    
    # Deletar campo
    del pessoa['cidade']
    
    return pessoa


def exemplo_dict_comprehension():
    """Demonstra dict comprehension."""
    square_dict = {x: x**2 for x in range(1, 6)}
    print(f"Quadrados: {square_dict}")
    return square_dict


def exemplo_verificacao_chave():
    """Demonstra verificação de existência de chave."""
    pessoa = {'nome': 'Amanda', 'idade': 19, 'cidade': 'São Luís'}
    
    if 'nome' in pessoa:
        return "A chave 'nome' existe no dicionário"
    else:
        return "A chave 'nome' não existe no dicionário"


def contagem_palavras(frase: str) -> dict:
    """
    Conta a frequência de palavras em uma frase.
    
    Exemplo:
        >>> contagem_palavras("Python é bom")
        {'Python': 1, 'é': 1, 'bom': 1}
    """
    contagem = {}
    palavras = frase.split()
    
    for palavra in palavras:
        contagem[palavra] = contagem.get(palavra, 0) + 1
    
    return contagem


def exemplo_completo():
    """Executa todos os exemplos de dicionários."""
    print("=== Dicionários ===\n")
    
    print("1. Operações básicas:")
    pessoa = exemplo_dicionario_pessoa()
    print(f"   Pessoa atualizada: {pessoa}\n")
    
    print("2. Dict Comprehension:")
    quadrados = exemplo_dict_comprehension()
    print()
    
    print("3. Verificação de chave:")
    print(f"   {exemplo_verificacao_chave()}\n")
    
    print("4. Contagem de palavras:")
    frase = "Python se tornou uma das linguagens de programação mais populares do mundo nos últimos anos."
    contagem = contagem_palavras(frase)
    print(f"   Contagem: {contagem}")
    print(f"   Total de palavras únicas: {len(contagem)}\n")


if __name__ == "__main__":
    exemplo_completo()
