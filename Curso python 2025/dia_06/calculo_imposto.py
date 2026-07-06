# %%

def calc_imposto(preco:float, tx_base:float, **kwargs) -> float:
    imposto = preco * tx_base

    for i in kwargs:
        print(i, kwargs[i])
        imposto += preco * kwargs[i]
    return imposto
# %%
calc_imposto(100, 0.03, icms=0.1, iss=0.05)
# %%

imposto_gerais = {
    'icsm': 0.1,
    'iss': 0.05,
}
calc_imposto(100, 0.03, **imposto_gerais)

# %%
