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
        escolha_user = input("Escolha: pedra, papel ou tesoura. ").lower()
        if escolha_user in escolhas_possíveis:
            pedra_papel_tesoura(escolha_user)
        else:
            print("Escolha inválida!")
        input("Digite qualquer tecla para jogar novamente. ")
play()



'''IMPLEMENTAR SISTEMA DE PONTUAÇÃO E REGISTRO DE RODADAS'''