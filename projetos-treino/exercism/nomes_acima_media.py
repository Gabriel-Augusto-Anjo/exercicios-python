import statistics

vetor_nome = ['Ana', 'Bruno', 'Carla', 'Diego', 'Eva']
vetor_nota = [8, 6, 9, 7, 5]
maior_media = []
media = float(statistics.mean(vetor_nota))

for i in range(5):
    if vetor_nota[i] > media:
        maior_media.append(vetor_nome[i])

print(f"Média: {media}")        
print(f"Acima da média: {maior_media}")        
