#Faça um programa que conte quantas vezes a letra “a” aparece em uma palavra

count = 0
word = input("Digite uma palavra: ").lower()

for letra in word:
    count += letra == "a"
        

print (f"A palavra '{word}' tem {count}'a'. ")