#%%
import requests

cep = input("Digite o CEP: ")

url = "https://viacep.com.br/ws/{cep}/json/"

resposta = requests.get(url.format(cep = cep))

if resposta.status_code == 200:
    print(resposta.json())
# %%
