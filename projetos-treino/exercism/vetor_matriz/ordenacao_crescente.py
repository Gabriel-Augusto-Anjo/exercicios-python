vetor = [7, 2, 9, 2, 5, 1, 8, 4, 6, 3]
n = len(vetor)

for i in range(n):
    for j in range(0, n - i - 1):
        if vetor[j] > vetor[j+1]:
            vetor[j+1], vetor[j] = vetor[j], vetor[j+1]

print(*vetor)
            
