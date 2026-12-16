matriz = [[4, 7, 2], [1, 5, 8], [3, 6, 9]]
diagonal = []
soma = 0
for i in range(3):
    for j in range(3):
        if i == j:
            diagonal.append(matriz[i][j])
            soma += matriz[i][j]

print(f"Diagonal principal: {diagonal}")
print(f"Soma: {soma}")
