#Econtre o maior número de uma lista, o menor e a média;
numeros=[]
maior=0

for i in range(5):
    numeros.append(int(input(f"Informe {i+1}º o número:")))
    if numeros[i] > maior:
        maior=numeros[i]
print(f"O maior número da lista {numeros} é {maior}")
menor=maior
for i in range(5):
    if numeros[i] < menor:
        menor=numeros[i]
print(f"O menor número da lista {numeros} é {menor}")

media=0
for i in range(5):
    media+=numeros[i]
media=media/5 #ou len(numeros)
print(f"A média dos números da lista {numeros} é {media}.")