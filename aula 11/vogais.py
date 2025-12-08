#Faça um programa que leia o nome do usuário, e conte a quantidade de vogais presente
usuario=input("Digite seu nome de usuário:")
vogais="aeiouAEIOU"
quantidade=0

for letra in usuario:
    if letra in vogais:
        quantidade+=1
print(f"Quantidade de vogais:{quantidade}")