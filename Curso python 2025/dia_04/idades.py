# %%
idades = [15, 22, 34, 42, 27, 19, 30]

print(idades)
# %%
idades.append(29)

print(idades)
# %%

idades = []

while True:
    idade = input("Digite uma idade: ")
    if idade =='':
        break
    idades.append(int(idade))

print(idades)

# %%
