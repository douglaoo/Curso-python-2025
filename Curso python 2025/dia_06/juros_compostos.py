# %%
def juros_compostos(anos):
    return 1000 * 1.13 ** anos
# %%
juros_compostos(5)
# %%
def juros_compostos(capital:int ,taxa:float ,anos:int) -> float:
    """ Juros_compostos serve para calcular o retorno financeiro de um investimento
    a partir de um capital, uma taxa de juros e o tempo em anos.
    
    capital:
    valor incial investido, em R$.

    taxa:
    um numero float que representa a taxa de juros anual, geralmente entre 0 e 1.

    anos:
    tempo em anos que o capital ficara investido.
    """
    return capital * (1 + taxa) ** anos
# %%
juros_compostos(1000, 0.13,5)

# %%
juros_compostos(capital = 1000, taxa = 0.13, anos = 5)

# %%

