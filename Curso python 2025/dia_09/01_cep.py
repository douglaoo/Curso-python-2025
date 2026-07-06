#%%

import requests
import json
from tqdm import tqdm

import pandas as pd

#%%
ceps = {
    "66040340",
    "66040100",
    "66040130",
    "66040200"
}

url = "https://viacep.com.br/ws/{cep}/json/"
dados = []
for i in tqdm(ceps):
    resposta = requests.get(url.format(cep=i))
    if resposta.status_code == 200:
        dados.append(resposta.json())
dados
#%%

dataset = pd.DataFrame(dados)
dataset.to_csv("ceps.csv", sep = ";") 

# %%

with open("ceps.json", "w", encoding = 'utf-8') as open_file:
    json.dump(dados, open_file, ensure_ascii= False, indent=4)
# %%
