def principal():
    pessoa = {'nome': 'Louis', 'idade': 23, 'cidade': 'Italva'}

    pessoa.update({'nome': 'Adir'})
    pessoa['nome'] = 'Ricardo'
    print(pessoa['nome'])

    pessoa['profissao'] = 'eletricista'

    del pessoa['cidade']

    square_secret_num = {x: x**2 for x in range(1,6)}
    print(square_secret_num)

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
            secret_num = int(input("Digite um número inteiro: "))
            if secret_num%2 == 0:
                print(f"O número {secret_num} é par.")
            else:
                print(f"O número {secret_num} é ímpar.")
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
    for secret_num in lista:
        if not isinstance(secret_num, int):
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
secret_num1 = float(input("Digite o primeiro número:"))
secret_num2 = float(input("Digite o segundo número: "))
op = input("Escolha a operação (| + | - | * | /| ): ")

soma = lambda x,y: x+y
subtração = lambda x,y: x-y
multiplicação = lambda x,y: x*y
divisão = lambda x,y: x/y if y != 0 else "Erro: Divisão por zero"

if op == "+":
    print(f"O resultado é: {soma(secret_num1,secret_num2)}")
elif op == "-":
    print(f"O resultado é: {subtração(secret_num1, secret_num2)}")
elif op == "*":
    print(f"O resultado é: {multiplicação(secret_num1, secret_num2)}")
elif op == "/":
    print(f"O resultado é: {divisão(secret_num1, secret_num2)}")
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
secret_num = int(input("Digite um número: "))

def soma(n):
    if n == 1:
        return 1
    return n + soma(n - 1)
print(f"A soma de 1 a {secret_num} é: {soma(secret_num)}")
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
    secret_numeros = "0123456789"
    especiais = "!@#$%&*"
 
    senha = [
        random.choice(maiusculas),
        random.choice(minusculas),
        random.choice(secret_numeros),     
        random.choice(especiais)    
    ]
 
    todos_caracteres = maiusculas + minusculas + secret_numeros + especiais
    senha.extend(random.choices(todos_caracteres, k=8))
    random.shuffle(senha)
    senha_final = ''.join(senha)
    return senha_final
 
print(f"Senha gerada: {gerar_senha()}")
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
#Implementar sistema de rodadas e contador de pontos.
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
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
def main():
    import random
    import os
    def you_win(secret_num):
        print(f"Parabéns! Você acertou o número {secret_num}")
        input("Digite 'Enter' para jogar novamente!")
        os.system('cls')
        main()
    def guess_the_secret_num():
        tentativas = 10
        secret_num = random.randint(1, 100)
        while tentativas != 0:
            try:
                print(f"Tentativas restantes: {tentativas}")
                guess = int(input("Tente adivinhar o número (1-100): "))
                tentativas -= 1
                if not 1 <= guess <= 100:
                    raise ValueError("Número fora do intervalo\nDigite um número entre 1 e 100.")
                if guess < secret_num:
                    print("Muito baixo!")
                elif guess > secret_num:
                    print("Muito alto!")
                else:
                    you_win(secret_num)
            except ValueError as e:
                print(f"Ëntrada inválida: {e}")
    guess_the_secret_num()
main()      
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#

'''
def operation(x, op, y):
    result = 0
    match op:
        case "+":
            result = (lambda x, y: x + y)(x,y)
        case "-":
            result = (lambda x, y: x - y)(x,y)
        case "*":
            result = (lambda x, y: x * y)(x,y)
        case "/":
            result = (lambda x, y: x / y)(x,y)
        case _:
            return "Opção inválida. Confira a operação escolhida."
    return result

def main():
    import os
    os.system('cls')
    try:
        num1 = float(input("Digite o primeiro número: "))
        op = input("Escolha a operação (+, -, *, /): ")
        num2 = float(input("Digite o segundo número: "))
        resultado = operation(num1, op, num2)
        print(f"Resultado: {resultado:.2f}")
        input("Digite 'Enter' para outra operação.")
        main()
    except ValueError:
        print("Erro: entrada inválida. Digite apenas números.")
    except ZeroDivisionError:
        print("Erro: divisão por zero não é permitida")
        input("Digite 'Enter' para outra operação.")
        main()
main()
'''

#CÓDIGO ACIMA IGNORADO POR DOCSTRING#
import os

lista_de_tarefas = [



]
def main():
    menu()
    escolher()
def voltar_ao_menu():
    input("Pressione 'Enter' para voltar ao menu principal. ")
    menu()
    escolher()
def menu():
    os.system('cls')
    print("--- Gerenciador de tarefas ---")
    print("1. Adicionar tarefa")
    print("2. Visualizar tarefa")
    print("3. Remover tarefa")
    print("4. Sair")
def escolher():
    try: 
        escolha = int(input("Escolha uma opção: "))
        match escolha:
            case 1:
                adicionar_tarefa()
            case 2:
                visualizar_tarefas()
            case 3:
                remover_tarefa()
            case 4:
                sair()
    except ValueError:
        print("Escolha inválida.\nEscolha uma opção entre 1 e 4")
        voltar_ao_menu()
def adicionar_tarefa():
    os.system('cls')
    tarefa = input("Digite a tarefa: ")
    lista_de_tarefas.append(tarefa)
    print("Tarefa adicionada!")
    voltar_ao_menu()
def visualizar_tarefas():
    os.system('cls')
    print("Tarefas:")
    if lista_de_tarefas:
        i = 1
        for tarefa in lista_de_tarefas:
            print((i),".",f"{tarefa}")
            i += 1
    else:
        print("Nenhuma tarefa listada.")
    voltar_ao_menu()
def remover_tarefa():
    try:
        tarefa = int(input("Digite o número da tarefa a ser removida: "))
        if lista_de_tarefas:
            print("Tarefa", (lista_de_tarefas[tarefa-1]), "removida")
            lista_de_tarefas.pop(tarefa - 1)
        else:
            print("Erro: nenhuma tarefa para remover.")
    except Exception:
        print("Erro: entrada inválida! Digite um número.")
    voltar_ao_menu()
def sair():
    os.system('cls')
    print("Saindo do gerenciador de tarefas. Até mais!")
#main()

#CÓDIGO ACIMA IGNORADO POR FUNCTION#


cédulas_disponíveis = [100, 50, 20, 10, 5, 2]

def main():
    saque()
def saque():
    try:
        saque = int(input("Digite o valor do saque: "))
        if saque <= 1:
            print("Erro: o valor deve ser positivo e maior que R$1.")
            main()
        else:
            print("Cédulas entregues:")
            for cédula in cédulas_disponíveis:
                quantidade = saque // cédula
                if quantidade > 0:
                    print(f"{quantidade} de R${cédula}")
                    saque = saque % cédula
                if saque == 1:
                    print("Faltando 1 real em moeda.")
                elif saque == 0:
                    print("Saque efetuado com sucesso!")
    except ValueError:
        print("Valor numérico inválido")
        main()
#main()

#CÓDIGO ACIMA IGNORADO POR FUNCTION#

lista_de_compras = []
armazenamento = ["pão", "papel higiênico", "alho", "água", "feijão", "máquina de lavar", "arroz"]

def main():
    verificar()
def verificar():
        while True:
            item = str(input("Digite o item que deseja verificar: "))
            if item in armazenamento:
                print(f"{item} já está em seu armazenamento.")
            elif item in lista_de_compras:
                print(f"Não se preocupe,\n{item} já está em sua lista de compras.")
            else:
                print(f"{item} está em falta.")
                add = str(input("Deseja adicioná-lo à lista de compras? (s/n) "))
                if add == "s":
                    print(f"{item} foi adicionado com sucesso.")
                    lista_de_compras.append(item)
            request = str(input("Deseja continuar a verificação? (s/n) "))
            if request == "n":
                break

#main()

#CÓDIGO IGNORADO POR FUNCTION#

lista_de_notas = []

def main():
    adicionar_notas()
    ordenar_notas()

def adicionar_notas():
    while True:
        nota = int(input("Digite sua nota: "))
        lista_de_notas.append(nota)
        print(f"Sua nota ({nota}) foi adicionada com sucesso!")
        request = str(input("Deseja adicionar outra nota? (s/n) "))
        if request == "n":
            break
        
def ordenar_notas():
    request = str(input("Deseja visualizar a lista de notas? (s/n) "))
    if request == "s":
        lista_de_notas.sort()
        print(lista_de_notas)
    else:
        return

#main()

#CÓDIGO IGNORADO POR FUNCTION#

lista_de_voluntários = []

def main():
    adicionar_nomes()
    listar_nomes()

def adicionar_nomes():
    print("---Lista de Voluntários---")
    while True:
        nome = str(input("Digite o nome do voluntário (ou 'sair' para encerrar): "))
        if nome != 'sair':
            lista_de_voluntários.append(nome)
            print(f"O nome {nome} foi adicionado à lista com sucesso!")
        else:
            print("Encerrando a lista")
            break

def listar_nomes():
    print("Voluntários registrados:", lista_de_voluntários)
    for voluntário in lista_de_voluntários:
        print(voluntário)

#main()

#CÓDIGO IGNORADO POR FUNCTION#

estoque_1 = ("Arroz", "Feijão", "Macarrão")
estoque_2 = ("Óleo", "Sal", "Açúcar")

def main():
    combinar_estoque()

def combinar_estoque():
    estoque_combinado = estoque_1 + estoque_2
    print(estoque_combinado)
#main()

#CÓDIGO IGNORADO POR FUNCTION#

# lista_de_convidados = ['Ana', 'Pedro', 'Carlos']

# print(f"Lista atual de convidados: {lista_de_convidados}")
# nome = str(input("Digite o nome do convidado que deseja adicionar: "))
# posicao = int(input("Digite a posição em que deseja colocá-lo "))
# lista_de_convidados.insert((posicao - 1), nome)
# print(f"Nova lista: {lista_de_convidados}")

# eventos_registrados = ['Encerramento', 'Palestra 3', 'Palestra 2', 'Abertura']
# eventos_registrados.reverse()
# print(f'Ordem corrigida: {eventos_registrados}')

# resultados = ["Ana", "Carlos", "Pedro"]
# print("Lista original:", resultados)

# erro = input("Digite o nome incorreto: ")
# if erro in resultados:
#     correto = input("Digite o nome correto: ")
#     posicao = resultados.index(erro)
#     resultados.remove(erro)
#     resultados.insert(posicao, correto)
#     print(f"O nome {erro} foi substituído por {correto}.")
#     print("Lista atualizada:", resultados)
# else:
#     print("Nome não encontrado.")

# pedidos = ['Sanduiche', 'Suco', 'Sobremesa']
# print(f'lista de pedidos: {pedidos}')
# pedidos.pop()
# print(f'pedidos atualizados = {pedidos}')

# notas = input('Digite as notas separadas por vírgula ').split(', ')
# quantidade = len(notas)
# soma = 0
# for nota in notas:
#     soma += float(nota)
# media = soma/quantidade
# print(f'A média é de: {media:.2f}')

'''Ou, código da Alura'''

# notas = input("Digite as notas dos alunos separadas por vírgula: ").split(", ")
# notas = [float(nota) for nota in notas]
# media = sum(notas) / len(notas)
# print(f"Média final da turma: {media:.2f}")

# dados = input('Digite os dados do aluno no formato Nome, Idade, Nota separados por vírgula ').split(', ')

# while dados:
#     nome, idade, nota = dados[0:3]
#     print(f'Aluno: {nome}\nIdade: {idade}\nNota: {nota}')
#     dados = dados[3:]

# class Banco:
#     def __init__(self, nome, endereço):
#         self._nome = nome
#         self._endereço = endereço

# class Agencia(Banco):
#     def __init__(self, nome, endereço, numero):
#         super().__init__(nome, endereço)
#         self._numero = numero
        