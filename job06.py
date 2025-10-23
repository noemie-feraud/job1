L = [1, 2, 3, 4, 5]

print(L)

def echange_valeur():
    L[0], L[-1] = L[-1], L[0]
    print(L)

echange_valeur()