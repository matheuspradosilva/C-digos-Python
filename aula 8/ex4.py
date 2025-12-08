#Faça um programa para percorrer uma lista de 5 números e imprima apenas o maior número da lista
numeros=[7,2,-10,-222,777]
maior=0
for num in numeros:
    if num>maior:
        maior=num
print(f"O maior número da lista é:{maior}")