# Solicite ao usuário o nome de uma fruta 
# e exiba o preço correspondente.
fruta = input("Digite o nome de uma fruta: ")

frutas = {
    "Maçã": "1.50",
    "Uva": "1.90",
    "Pera": "1.25",
    "Banana": "2.75",
    "Laranja": "0.65",
    "Limão": "1.25",
    "Goiaba": "2.15",
    "Abacaxi": "3.20",
    "Jaca": "5.80"
}
if fruta in frutas:
    print(frutas[fruta])
else:
    print("Fruta não encontrada. Digite uma fruta válida.")