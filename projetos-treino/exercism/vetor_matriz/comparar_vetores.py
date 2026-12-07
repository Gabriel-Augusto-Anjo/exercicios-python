print("A:")
vetor_a = [int(input()) for _ in range(5)]
print("B:")
vetor_b = [int(input()) for _ in range(5)]
posicoes = []

for i in range(5):
    if vetor_a[i] == vetor_b[i]:
        posicoes.append(i)

if len(posicoes) == 0:
    print("NENHUMA POSIÇÃO")
else:
    print(f"Posições iguais: {posicoes}")            
