L = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]
ma_liste_arrondie = []

print(L)

for nombre in L:
    
    partie_entiere = int(nombre)
    partie_decimale = nombre - partie_entiere

    if partie_decimale >= 0.5:
        nombre_arrondi = partie_entiere + 1
    
    else:
        nombre_arrondi = partie_entiere

    ma_liste_arrondie.append(nombre_arrondi)

longueur = 0
for element in ma_liste_arrondie:
    longueur += 1

tri_termine = False

while not tri_termine:
    tri_termine = True

    i = 0

    while i < (longueur - 1):

        if ma_liste_arrondie[i] > ma_liste_arrondie[i + 1]:

            ma_liste_arrondie[i], ma_liste_arrondie[i + 1] = ma_liste_arrondie[i + 1], ma_liste_arrondie[i]

            tri_termine = False
        
        i += 1

print(ma_liste_arrondie)