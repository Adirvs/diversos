def principal():
    pessoa = {'nome': 'Louis', 'idade': 23, 'cidade': 'Italva'}

    pessoa.update({'nome': 'Adir'})
    pessoa['nome'] = 'Ricardo'
    print(pessoa['nome'])

    pessoa['profissao'] = 'eletricista'

    del pessoa['cidade']

    square_num = {x: x**2 for x in range(1,6)}
    print(square_num)

    pessoa = {'nome': 'Amanda', 'idade': 19, 'cidade': 'São Luís'}
    if 'nome' in pessoa: print("A chave 'nome' existe no dicionário")
    else: print("A chave 'nome' não existe no dicionário")

    frase = "Python se tornou uma das linguagens de programação mais populares do mundo nos últimos anos."
    contagem_palavras = {}
    palavras = frase.split()
    for palavra in palavras:
        contagem_palavras[palavra] = contagem_palavras.get(palavra, 0) + 1
    print(contagem_palavras)

    print (len(contagem_palavras))
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def total_de_dias():
    day_a = int(input("Informe os dias para a atividade A: "))
    day_b = int(input("Informe os dias para a atividade B: "))
    day_c = int(input("Informe os dias para a atividade C: "))

    if all(d >= 0 for d in [day_a, day_b, day_c]):
        total = day_a+day_b+day_c
        print(f"O tempo total do projeto é de {total} dias.")
    else:
        print("Erro: os dias não podem ser negativos.")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def alerta_temp():
    while True:
        actual_temp = int(input("Digite a temperatura atual: "))
        if actual_temp > 25:
            print("Alerta! Temperatura acima do limite permitido")
        else:
            print("Temperatura dentro do esperado.")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def calculo_do_imc():
    peso = float(input("Digite seu peso (kg): "))
    altura = float(input("Digite sua altura (m): "))

    imc = peso/(altura**2)
    print(f"seu IMC é: {imc}")
    if imc < 18.5:
        print("Você está abaixo do peso.")
    elif imc < 25:
        print("Seu peso está normal.")
    else:
        print("Você está acima do peso.") 
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def controle_orçamento():
    total_de_despesas = float(input("Digite o total de despesas do mês (R$): "))
    print(f"Você gastou um total de {total_de_despesas} reais.")
    limite_de_despesas = 3000
    if total_de_despesas > limite_de_despesas:
        print("Atenção! Você ultrapassou o limite do orçamento")
    else:
        print("Parabéns! Seus gastos estão dentro do orçamento.")
        restante = limite_de_despesas - total_de_despesas
        print(f"Ainda sobraram {restante} reais para o próximo mês!")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def acesso_ao_escritorio():
    try:
        actualtime = int(input("Digite a hora atual (formato 24h): "))
        if 8 <= actualtime <= 18:
            print("Acesso autorizado.")
        else:
            print("Acesso negado.")
    except Exception as e:
        print("Formato inválido de hora.")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def calculo_de_media():
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))

    media = (nota1 + nota2 + nota3)/3
    print(f"{media:.2f}")
    if media < 5:
        print("O aluno foi reprovado.")
    elif media < 7:
        print("O aluno está de recuperação.")
    else:
        print("O aluno foi aprovado!")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def calculo_de_pedágio():
    while True:
        distancia_percorrida = int(input("Digite a distância percorrida (em km): "))
        if distancia_percorrida <= 100:
            print("Valor do pedágio: R$10,00")
        elif distancia_percorrida <= 200:
            print("Valor do pedágio: R$20,00")
        else:
            print("Valor do pedágio: R$30,00")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def par_ou_impar():
    while True:
        try:
            num = int(input("Digite um número inteiro: "))
            if num%2 == 0:
                print(f"O número {num} é par.")
            else:
                print(f"O número {num} é ímpar.")
        except Exception as e:
            print("Número inválido.")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def aprovação_de_empréstimo():
    renda_mensal = float(input("Digite o valor da sua renda mensal: "))
    parcela = float(input("Digite o valor da parcela desejada: "))


    if renda_mensal > 2000 and parcela <= 0.3 * renda_mensal:
        print("Empréstimo autorizado.")
    elif renda_mensal <= 2000:
        print("Empréstimo negado: renda insuficiente.")
    else:
        print("Empréstimo negado: parcela acima de 30% da renda")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

#LAÇOS FOR E WHILE

def contador_de_segundos():
    segundos = 10

    for i in range(10, 0, -1):
        if i%2==0:
            print(f"Faltam apenas {i} segundos - Não perca essa oportunidade!")
        else:
            print(f"A contagem continua: {i} segundos restantes.")
    print("Aproveite a promoção agora!")
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def filtragem_de_livros():
    livros = [
    {"nome": "1984", "estoque": 5},
    {"nome": "Dom Casmurro", "estoque": 0},
    {"nome": "O Pequeno Príncipe", "estoque": 3},
    {"nome": "O Hobbit", "estoque": 0},
    {"nome": "Orgulho e Preconceito", "estoque": 2}
]
    for livro in livros:
        if livro["estoque"] == 0:
            continue
        print(f"Livro disponível: {livro["nome"]}")

#CÓDIGO ACIMA IGNORADO POR FUNCTION#

def cadastro_site_de_leitura():
    while True:
        user = str(input("Digite o seu nome de usuário: "))
        password = str(input("Digite a sua senha: "))

        if len(user) < 5:
            print("O nome de usuário deve ter pelo menos 5 caracteres.")
        elif len(password) < 8:
            print("A senha deve ter pelo menos 8 caracteres.")
        else:
            print("Cadastro realizado com sucesso!")
            break
#CÓDIGO ACIMA IGNORADO POR FUNCTION#

#FUNCIONS
'''
def calculando_a_idade(ano_nascimento, ano_atual):
    return ano_atual - ano_nascimento
nascimento = int(input("Digite o ano de nascimento: "))
atual = int(input("Digite o ano atual: "))
idade = calculando_a_idade(nascimento, atual)
print(f"A idade é {idade} anos.")
'''
#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
def contador_de_caracteres(palavra):
    return len(palavra)
palavra = input("Digite uma palavra: ")
print(f"Essa palavra tem {contador_de_caracteres(palavra)} caracteres.")
'''
#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
def saudacao_personalizada(hora):
    if hora < 12:
        return "Bom dia!"
    elif hora <18:
        return "Boa tarde!"
    else:
        return "Boa noite!"
hora = int(input("Digite a hora atual (0-23): "))
print(saudacao_personalizada(hora))
'''
#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
telefones = ["11987654321", "21912345678", "31987654321", "11911223344"] 

def conversor_de_telefone(lista_de_telefone):
    return [int(telefone) for telefone in lista_de_telefone]

def verificar(lista):
    for num in lista:
        if not isinstance(num, int):
            return "Erro na conversão."
    return "Todos os números foram convertidos corretamente!"

lista_convertida = conversor_de_telefone(telefones)
print(verificar(lista_convertida))
'''
#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
valores = input("Digite os valores das vendas: ").split()
total = sum(map(float, valores))
print(f"O total de vendas foi: {total}")

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#


lista = input("Digite os números separados por espaço: ").split()
pares = filter(lambda x: int(x)%2==0, lista)
print("Números pares:", " ".join(pares))


#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

produtos = input("Digite os produtos separados por vírgula: ").split(",")
preços = input("Digite os preços separados por vírgula: ").split(",")

for i,x in zip(produtos, preços):
    print(f"{i.strip()}: {x.strip()}")
'''
#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
num1 = float(input("Digite o primeiro número:"))
num2 = float(input("Digite o segundo número: "))
op = input("Escolha a operação (| + | - | * | /| ): ")

soma = lambda x,y: x+y
subtração = lambda x,y: x-y
multiplicação = lambda x,y: x*y
divisão = lambda x,y: x/y if y != 0 else "Erro: Divisão por zero"

if op == "+":
    print(f"O resultado é: {soma(num1,num2)}")
elif op == "-":
    print(f"O resultado é: {subtração(num1, num2)}")
elif op == "*":
    print(f"O resultado é: {multiplicação(num1, num2)}")
elif op == "/":
    print(f"O resultado é: {divisão(num1, num2)}")
else:
    print("Operação inválida")
'''
#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
def jaldo(n):
    def jennifer(x):
        return x - ((n/100) * x)
    return jennifer

porcentagem = float(input("Digite a porcentagem de desconto: "))
valor = float(input("Digite o valor da compra: "))

desconto = jaldo(porcentagem)
total = desconto(valor)
print(f"O preço final com desconto é de R${total:.2f}")
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
num = int(input("Digite um número: "))

def soma(n):
    if n == 1:
        return 1
    return n + soma(n - 1)
print(f"A soma de 1 a {num} é: {soma(num)}")
'''
'''
def calcular_total_com_gorjeta(valor, porcentagem):
    gorjeta = (porcentagem/100 * valor)
    total = valor + gorjeta
    return gorjeta, total
valor = float(input("Digite o valor da conta: "))
porcentagem = float(input("Digite a porcentagem da gorjeta: "))

gorjeta, total = calcular_total_com_gorjeta(valor, porcentagem)
print(f"Valor da gorjeta: R${gorjeta:.2f}")
print(f"Valor total a pagar: R${total:.2f}")
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
def validar_cpf(cpf):
    if not cpf.isdigit():
        return "Erro: o CPF deve conter apenas números."
    if len(cpf) != 11:
        return "Erro: o CPF deve ter exatamente 11 dígitos."
    return "CPF válido."

cpf = str(input("Digite o seu CPF: "))
print(validar_cpf(cpf))
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
def contar_vogais(texto):
    vogais = "aeiouáéíóúãâêîôû"
    quantidade = 0
    for i in texto.lower():
        if i in vogais:
            quantidade += 1
    return quantidade
texto = input("Digite um texto: ")
print(f"O texto contém {contar_vogais(texto)} vogais.")
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
texto = input("Digite um texto: ").split()
print(texto)
def identificador_de_palavras_longas(texto):
    quantidade = 0
    palavras_longas = []
    for palavra in texto:
       if len(palavra) > 10:
           palavras_longas.append(palavra)
           quantidade += 1
    return palavras_longas, quantidade

palavras_longas, quantidade = identificador_de_palavras_longas(texto)
if not palavras_longas:
    print("Nenhuma palavra longa foi encontrada.")
else:
    print(f"{quantidade} palavras longas encontradas: {palavras_longas}")
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
import random
 
def gerar_senha():
    maiusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    minusculas = "abcdefghijklmnopqrstuvwxyz"
    numeros = "0123456789"
    especiais = "!@#$%&*"
 
    senha = [
        random.choice(maiusculas),
        random.choice(minusculas),
        random.choice(numeros),     
        random.choice(especiais)    
    ]
 
    todos_caracteres = maiusculas + minusculas + numeros + especiais
    senha.extend(random.choices(todos_caracteres, k=8))
    random.shuffle(senha)
    senha_final = ''.join(senha)
    return senha_final
 
print(f"Senha gerada: {gerar_senha()}")
'''
import random
import os
escolhas_possíveis = ["pedra", "papel", "tesoura"]

def pedra_papel_tesoura(escolha_user):
    escolha_system = random.choice(escolhas_possíveis).lower()
    if escolha_user == escolha_system:
        tie(escolha_system)
        return
    elif escolha_user == "pedra":
        if escolha_system == "papel":
            computer_win(escolha_system)
        else:
            computer_lose(escolha_system)
    elif escolha_user == "papel":
        if escolha_system == "tesoura":
            computer_win(escolha_system)
        else:
            computer_lose(escolha_system)
    else:
        if escolha_system == "pedra":
            computer_win(escolha_system)
        else:
            computer_lose(escolha_system)
def computer_win(escolha_system):
    print(f"O computador escolheu {escolha_system}!\nO computador venceu!")
def computer_lose(escolha_system):
    print(f"O computador escolheu {escolha_system}!\nO usuário venceu!")
def tie(escolha_system):
    print(f"O computador escolheu {escolha_system}!\nEmpate!")

def play():
    while True:
        os.system('cls')
        escolha_user = input("Escolha: pedra, papel ou tesoura. ").strip().lower()
        if escolha_user in escolhas_possíveis:
            pedra_papel_tesoura(escolha_user)
        else:
            print("Escolha inválida! Tente novamente!")
        input("Digite qualquer tecla para jogar novamente. ")
play()

        


