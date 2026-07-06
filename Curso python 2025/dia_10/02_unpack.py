#%%

A = 1
B = 5

print(A)
print(B)

# %%

C = A
A = B
B = C 
print(A)
print(B)

# %%

A, B = B, A
print(A)
print(B)

# %%

nova = A, B
nova
#%%

a,b, *resto = 1,2,3,4,5,6,7,78,8,7,8,87,7,6,66,5
print(a, b, resto)
#%%

*resto , a , b = 1,2,3,4,5,6,7,78,8,7,8,87,7,6,66,5
print(a,b,resto)
#%%

a, *resto, b = 1,2,3,4,5,6,7,78,8,7,8,87,7,6,66,5
print(a,b,resto)
#%%

def soma(a, *args):
    total = a + sum(args)
    return total

soma(1, 2, 5, 6, 7, 8, 9)

#%%

def soma_quatro(a,b,c,d):
    return a + b + c + d

values = [1,2,3,4]
soma_quatro(*values)

#%%

soma(*values)

# %%

dados = {"nome":"douglas", "sobrenome":"lima"}
for i, j in dados.items():
    print(i, j)

# %%

