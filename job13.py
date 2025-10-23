# L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
# nouvelle_liste = []

# doublon = 1

# for n in L:
#     if n == n :
#         doublon += 1
#         L.remove(n)
#     else:
#         nouvelle_liste.append(n)

# print(f"Liste de départ : {L}")
# print(f"Voici la liste sans doublon : {nouvelle_liste}")

# L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
# nouvelle_liste[]:



# for nombre in L:
#         if nombre not in nouvelle_liste:
#             nouvelle_liste.append(nombre)
# print(nouvelle_liste)



L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
nouvelle_liste = []

for nombre in L:
    
    est_deja_dedans = False
    
    for element_unique in nouvelle_liste:
        if nombre == element_unique:
            est_deja_dedans = True
            break 
    
    if est_deja_dedans == False:
        nouvelle_liste.append(nombre)

print(nouvelle_liste)
