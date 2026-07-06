# %%

idades = [25,30,29,88,24,56]

print(idades)
# %%

doug = ['Doug','lima', 34 , False, 'casado', 2500.00]
print(doug)
# %%

type(doug)

# %%

print(doug[4])

# %%

idades = [25,30,29,88,24,56]
print('a soma das idades é ',sum(idades))
print('a quantidade de idades é ',len(idades))
print('a média das idades é ' ,sum(idades)/len(idades))
print('a menor idade é ',min(idades))
print('a maior idade é ',max(idades))
# %%

doug = ['Doug','lima', 34 , False, 'casado', 2500.00,['dilma','lula','jones']]

print(doug[6])
print(doug[6][0])

# %%

doug[-1]

# %%
doug = ['Doug',
        'lima',
        34 ,
        False,
        'casado',
        2500.00,
        ['dilma','lula','jones'],
        ['sp','rj','mg'],
        ['vermelho','azul','verde','branco','preto']]

print(doug[8][0])


# %%

doug[0:6]
# %%

doug[-1][-1]
# %%
doug[-2][-2:]
# %%
doug[-2][1:3]
# %%
doug[-3][-1]
# %%
doug[-1][2:6]
# %%
doug[8][1:]
# %%
doug[8][:3]
# %%
# doug[start:stop]
# %%
estados = doug[7]
estados[::-1]
# %%
