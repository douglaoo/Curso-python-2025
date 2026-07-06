# Escreva um programa que receba uma lista de números do usuário e 
# conte quantas vezes um número específico aparece na lista. 
# Solicite ao usuário um número e exiba a contagem.

# %%

lista = [1,2,3,4,5,1,2,1,1,1,1,1,1,6,7,8,9,1,3,3,3,4,5,5,5,5,5,5,5,5,5]

numero = input('digite um numero para fazer a contagem: ')
numero = int(numero)

contador = 0
for i in lista:
    if i == numero:
        contador +=1
print(' quantidade de ',numero,' na lista é ', contador)
# %%
