import random

print("Escolha: ")
print("1 - pedra")
print("2 - papel")
print("3 - tesoura")
escolha = int(input())

escolhapc = random.randint(1, 3)

if escolha == 1 and escolhapc == 2:
    print("PC ganhou!!")
elif escolha == 1 and escolhapc == 3:
    print("Você ganhou!!")
elif escolha == 2 and escolhapc == 1:
    print("Você ganhou!!")
elif escolha == 2 and escolhapc == 3:
    print("PC ganhou!!")
elif escolha == 3 and escolhapc == 1:
    print("PC ganhou!!")
elif escolha == 3 and escolhapc == 2:
    print("Você ganhou!!")
elif escolha == escolhapc: 
    print("empate")
else:
    print("Digita um numero entre as opções random")

print(f"minha escolha {escolha}")
print(f"escolha maquina {escolhapc}") 