# %%

nome_arquivo = "historia.txt"

with open(nome_arquivo) as open_file:
    conteudo = open_file.read()

print(conteudo)

# %%

# abre o aquivo em formato de leitura
print(open_file)

# %%

# Lê os dados do arquivo
conteudo = open_file.read()
print(conteudo)

# %%

# Fecha o arquivo
open_file.close()

# %%

print(open(nome_arquivo).read())
# %%
