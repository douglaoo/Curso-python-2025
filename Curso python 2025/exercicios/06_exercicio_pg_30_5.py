# Faça um programa que verifique se a pessoa pertence à família “calvo” ou “silva”.
nome = input("Digite seu nome completo ")
nome_split = nome.lower().split(" ")

if 'calvo' in nome_split:
    print("voce pertence a familia calvo")

if 'silva' in nome_split:
    print("voce pertence a familia silva")

if 'calvo' not in nome_split and 'silva' not in nome_split:
    print("essa pessoa não é silva nem calvo")