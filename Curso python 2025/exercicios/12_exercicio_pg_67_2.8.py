# Escreva um programa que solicite ao usuário frases. 
# Para parar de solicitar frases, ele pode apenas apertar o “enter”.
# Seu programa deve apresentar cada frase e quantas vezes ela foi repetida.
frases_contagem = {}

while True:
    frase = input("Digite uma frase: ")
    if frase == "":
        break
    if frase not in frases_contagem:
        frases_contagem[frase] = 1
    else:
        frases_contagem[frase] += 1

for frase in frases_contagem:
    print(frase, "->", frases_contagem[frase])