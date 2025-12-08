'''Faça um programa que leia 10 números inteiros e armazene-os num vetor. Armazene os números pares no vetor PAR e os vetores IMPARES no vetor impar. Imprima os 3 vetores.'''

#Separar vetores

vetor=[]
vetor_par=[]
vetor_impar=[]

#Adicionar a lista 10 números

for i in range(10):
    vetor.append(int(input(f"Informe {i+1}º o número:")))
#ímpar ou par
    if vetor[i] % 2==0:
        vetor_par.append(vetor[i])
    else:
        vetor_impar.append(vetor[i])
print(f"A Lista de vetores é:{vetor},A lista de vetores ímpares é:{vetor_impar},A lista de vetores pares é:{vetor_par}")