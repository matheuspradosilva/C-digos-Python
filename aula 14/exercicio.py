#Ler uma matriz 5x5 e um valor X da entrada
#Objetivo: Pesquise o valor x na matriz e exiba sua localização(Linha e coluna) se encontrado, ou uma mensagem "não encontrado" se não estiver presente.

linhas=int(input("Informe a quantidade de linhas:"))
colunas=int(input("Informe a quantidade de colunas:"))
while linhas!=colunas:
    print("A matriz não é quadrada, por favor insira novamente!")
    linhas=int(input("Informe a quantidade de linhas:"))
    colunas=int(input("Informe a quantidade de colunas:"))

matriz=[]
linha=[]

for i in range(linhas):
    for j in range(colunas):
        if i==j:
            linha.append(1)
        else:
             linha.append(0)
    matriz.append(linha)
    linha=[]

for i in range(linhas):
        print(matriz[i])

    