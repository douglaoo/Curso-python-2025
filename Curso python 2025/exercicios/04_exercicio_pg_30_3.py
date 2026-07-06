# Faça o programa de uma sorveteria, onde o usuário pode escolher:
# Tipo de sorvete: casquinha (R$1,00), cascão (R$2,50), cestinha (R$4,00)
# Sabor do sorvete: morango, creme, chocolate
# Cobertura: Caramelo (R$1,50), morango (R$1,50), chocolate (R$1,50), sem cobertura (R$0,00)
texto_1 = """
Escolha um tipo de sorvete:
(1) casquinha: R$1,00
(2) cascão: R$2,50
(3) cestinha: R$4,00
"""
opcao = input(texto_1)

valor_item = 0 
if opcao == '1':
    valor_item = 1.00
elif opcao == '2':
    valor_item = 2.50
elif opcao == '3':
    valor_item = 4.00

texto_2 = """
Escolha um sabor de sorvete:
(1) morango
(2) creme
(3) chocolate
"""
opcao = input(texto_2)
sabor = 0
if opcao == '1':
    sabor = 'morango'
elif opcao == '2':
    sabor = 'creme'
elif opcao == '3':
    sabor = 'chocolate'

if sabor == 0:
    print('Opção inválida, escolha entre 1 ou 2 ou 3')    

opcao = input('Deseja adicionar cobertura? (s/n) ')

texto_3 = """
    escolha uma cobertura:
    (1) caramelo: R$1,50
    (2) morango: R$1,50
    (3) chocolate: R$1,50
    (4) sem cobertura: 
    """

if opcao == 's':
    opcao_cobertura = input(texto_3)
    if opcao_cobertura == '1':
        valor_item += 1.50
    elif opcao_cobertura == '2':
        valor_item += 1.50
    elif opcao_cobertura == '3':
        valor_item += 1.50
    elif opcao_cobertura == '4':
        valor_item += 0.00
    else:
        print("opção inválida, escolha entre 1 ou 2 ou 3 ou 4")


txt = f"seu sorvete {sabor} custa R${valor_item:.2f}"
print(txt)