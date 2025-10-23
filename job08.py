#version1

L = [8, 24, 27, 48, 2, 16, 9, 7, 84, 91]
pair = []

for n in L :
    if n % 2 == 0:
        pair.append(n)

somme_pair = sum(pair)

print(f"La somme de l'ensemble des nombres pairs est : {somme_pair} ")

#version2
# L = [8, 24, 27, 48, 2, 16, 9, 7, 84, 91]

# somme = 0 

# for n in L:
#     if n % 2 == 0:
#         somme += n

# print(f"La somme de l'ensemble de nombre pair = {somme} ")
       
       