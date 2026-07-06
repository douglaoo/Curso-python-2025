# %%

# Pares de chavez - valor 

dados_doug = {"nome": "Douglas",
              "idade": 30,
              "altura": 1.85,
              "filhos": False,
              "fuldade": ["fisica", "matematica"],
              "cargos":[
                  {"nome":"ds junior","empresa":"softplan"},
                  {"nome":"ds junior","empresa":"boticario"}]
              }

print(dados_doug)
# %%

print(dados_doug["cargos"][-1]["empresa"])

# %%
dados_doug["cargos"][0]["empresa"]

# %%

dados_doug["estado civil"] = "casado"
# %%
dados_doug.keys()
# %%

print("chaves:", dados_doug.keys())
print("valores:", dados_doug.values())
print("itens:", dados_doug.items())
# %%

for i in dados_doug:
    print(i,"->", dados_doug[i])
# %%

dados_doug['estado civil'] = "solteiro"
# %%
dados_doug
# %%
