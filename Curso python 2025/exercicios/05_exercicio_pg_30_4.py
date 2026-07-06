# Faça um programa que verifique se a pessoa pertence à família “calvo”.
nome = input("Digite o seu nome completo ")
nome = nome.lower()

if 'calvo' in nome:
    print("Você pertence à família calvo")
else:
    print("Você não pertence à família calvo")
