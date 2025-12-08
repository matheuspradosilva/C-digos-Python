#Faça um programa que leia um vetor de 5 números inteiros e mostre-os

vetor=[]
for i in range(5):
    vetor.append(int(input(f"Informe {i+1}º o número:")))
print(vetor)