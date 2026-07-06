# Construa um programa que realiza o sorteio de um número entre 1 e 15.
# O usuário terá 3 chances de acertar o valor.
# A cada tentativa você deve informar se o chute e maior ou menor que o número sorteado.
# Caso o usuário acerte, dê os parabéns.
import random

def get_input():
    while True:
        try:
             numero_usuario = int(input("Digite um número entre 1 e 15: "))
        except ValueError as err:
             print("Valor inválido, por favor digite um número entre 1 e 15.")
             continue
            
        if  1 <= numero_usuario <= 15:
             return numero_usuario

    
def check_numbers(numero_sorteio, numero_usuario):

    if numero_usuario == numero_sorteio: 
        print("Parabens!! você acertou o número") 
        return True

    elif numero_usuario > numero_sorteio:
        print("Muito alto, tente um numero menor")
        return False
    else:
        print("Muito baixo, tente um numero maior")
        return False
    
numero_sorteio = random.randint(1, 15)

for i in range(3):

    numero_usuario = get_input()
    if check_numbers(numero_sorteio = numero_sorteio, numero_usuario = numero_usuario):
        break
    
else:
    print("Suas chances acabaram")

    

