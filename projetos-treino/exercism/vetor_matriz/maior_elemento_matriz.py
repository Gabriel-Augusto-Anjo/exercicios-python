matriz = [
    [4, 7, 2, 1],
    [9, 5, 8, 3],
    [6, 12, 10, 11],
    [0, 4, 12, 2]
]
maior = 0
linha = 0
coluna = 0

for i in range(4):
    for j in range(4):
        if matriz[i][j] > maior:
            maior = matriz[i][j]
            linha = i
            coluna = j

print(f"Maior valor: {maior}")
print(f"Primeira posição: linha {linha}, coluna {coluna}")
