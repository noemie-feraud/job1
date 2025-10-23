L = [8, 24, 27, 48, 2, 16, 9, 102, 7, 84, 91]

print(L)


nombre = 0
for element in L:
    nombre += 1

for _ in range (nombre):
    for i in range (nombre - 1):
        if L[i] > L[i + 1]:
            L[i], L[i + 1] = L[i +1 ], L[i]

print(f"\nOrdre croissant {L}")

