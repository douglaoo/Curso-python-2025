# %%

arquivo = "data.csv"

with open(arquivo) as open_file:
    lines = open_file.readlines()



# %%

dados = dict()

chaves = lines[0].strip("\n").split(";")

for c in chaves:
    dados[c] = []

dados
# %%

nome = "Douglas Lima"
nome.split(" ")
# %%
dados = dict()

chaves = lines[0].strip("\n").split(";")

for e in chaves:
    dados[e] = []

for q in lines[1:]:
    valores = q.strip("\n").split(";")
    for w in range(0,len(valores)):
        dados[chaves[w]].append(valores[w])

dados


# %%

idades = []
for i in dados["idade"]:
    idades.append(int(i))

media = sum(idades) / len(idades)
media
# %%
