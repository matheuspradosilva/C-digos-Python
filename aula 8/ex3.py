#Faça uma lista com 5 números. Percorra essa lista e calcule a soma total dos números.

numeros=[7,4,12,3,6]
soma=0
for num in numeros:
    soma=soma + num # (soma += num) é a mesma coisa que (soma = soma + num)
    print("Lista:",numeros)
    print("Soma dos números:",soma)
    
