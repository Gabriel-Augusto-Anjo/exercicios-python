def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1   
        
    termos = [0, 1]
    
    for i in range(2, n + 1):
        proximo = termos[-1] + termos[-2]
        termos.append(proximo)

    return termos[-1]    


print(fibonacci(1))    
