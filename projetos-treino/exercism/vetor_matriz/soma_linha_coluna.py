matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
soma_linha = []
soma_coluna = []
soma1 = 0

for i in range(3):
    soma1 = 0
    soma2 = 0
    for j in range(3):
        soma2 += matriz[i][j]
        soma1 += matriz[j][i]
    soma_linha.append(soma2)
    soma_coluna.append(soma1)
    
print(f"Soma das linhas: {soma_linha}")        
print(f"Soma das colunas: {soma_coluna}")        
