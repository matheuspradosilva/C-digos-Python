#Faça um programa que peça 5 números do usuário e imprima o maior desses números

numeros=[]
maior=0

for i in range(5):
    numeros.append(int(input("Insira um número:")))
    if numeros[i]>maior:
        maior=numeros[i]
print("O maior número da lista é:",maior)
