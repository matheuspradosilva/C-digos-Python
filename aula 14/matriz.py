#Declare uma matriz 5x5
#Objetivo: Preencha a diagonal principal com 1s e todos os outros elementos com 0s. No final, exiba a matriz resultante.

matriz=[[0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0],
        [0,0,0,0,0]]

for i in range(5):
    for j in range(5):
        if i==j:
            matriz[i][j]=1

for i in range(5):
    print(matriz[i])