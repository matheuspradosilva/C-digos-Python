contador=0
while contador<3:
    contador+=1
    print(contador)

'''numero=1
while numero!=0:
    numero=int(input("Informe um número:"))
    print(numero)'''

numero2=1
while True:
    numero2=int(input("Digite um número:"))
    print(numero2)
    if numero2%2==0:
        print("Seu número é par!")
        break