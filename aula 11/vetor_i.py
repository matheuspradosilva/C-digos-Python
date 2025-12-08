#Faça um programa que leia um vetor de 10 números reais e mostre:

vetor=[]
#Preencho o vetor com 10 números
for i in range(10):
    vetor.append(float(input("Insira um número da lista:")))
#Imprimir na ordem inversa
for i in range(9,-1,-1):
    print(vetor[i])