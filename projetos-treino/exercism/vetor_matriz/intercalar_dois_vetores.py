print("Vetor A:")
vetor_a = [int(input()) for _ in range(5)]
print("Vetor B:")
vetor_b = [int(input()) for _ in range(5)]
vetor_c = []

for i in range(5):
    vetor_c.append(vetor_a[i])
    vetor_c.append(vetor_b[i])

print("Vetor C: ")
print(*vetor_c)        
