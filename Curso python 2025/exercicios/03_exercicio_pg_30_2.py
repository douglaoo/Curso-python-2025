# Faça um programa que vende uma garrafa de água:
# Se o cliente escolher água mineral natural, será cobrado R$1,50
# Se o cliente escolher água mineral com gás, será cobrado R$2,50
# Altere o programa anterior para considerar a quantidade de garrafas de água
texto ="""
Escolha o tipo de água que seseja comprar:
(1) Água mineral natural - R$1,50
(2) Água mineral com gás - R$2,50
"""
opcao = input(texto)


valor_item = 0 
if opcao == '1':
    valor_item = 1.50
elif opcao == '2':
    valor_item = 2.50

if valor_item == 0:
    print('Opção inválida, escolha entre 1 ou 2')    

else:
    qnt = input('Quantas garrafas você deseja comprar? ')
    qnt = int(qnt)
    valor_total = valor_item * qnt
    print('sua conta é R$',valor_total)
