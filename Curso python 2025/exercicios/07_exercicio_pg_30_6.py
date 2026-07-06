# Faça um programa que verifique se o item 
# que a pessoa escolheu para comprar na loja está na 
# lista: laranja, cerveja, miojo, carvão, picanha.

lista = ['laranja', 'cerveja', 'miojo', 'carvão', 'picanha']
checagem = input('insira o item que você deseja comprar: ')
if checagem in lista:
    print('temos esse item em estoque')
else:
    print('não temos esse item em estoque')