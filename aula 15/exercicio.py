#Ler duas matrizes 4x4 da entrada do usuário
#Tarefa: Ler duas matrizes 4x4 da entrada do usuário
#Objetivo: Crie uma terceira matriz que contenha os valores mais altos de cada posição correspondente das duas matrizes.

matriz1=[[0,0,0,0],
         [0,0,0,0],
         [0,0,0,0],
         [0,0,0,0]]

matriz2=[[0,0,0,0],
         [0,0,0,0],
         [0,0,0,0],
         [0,0,0,0]]

matriz_maior=[[0,0,0,0],
              [0,0,0,0],
              [0,0,0,0],
              [0,0,0,0]]

matriz1[0][0]=15

for i in range(4):
    for j in range(4):
        matriz1[i][j]=int(input("Insira um número:"))
for i in range(4):
    for j in range(4):
        matriz2[i][j]=int(input("Insira um número:"))

for i in range(4):
    for j in range(4):
        if matriz1[i][j]>matriz2[i][j]:
            matriz_maior[i][j]=matriz1[i][j]
        elif matriz2[i][j]>matriz1[i][j]:
            matriz_maior[i][j]=matriz2[i][j]
        else:
            matriz_maior[i][j]=matriz1[i][j]


print("Matriz 1")
for i in range(4):
    print(matriz1[i])
print("Matriz 2")
for i in range(4):
    print(matriz2[i])
print("-----------------------------")
print("Matriz Maior")
for i in range(4):
    print(matriz_maior[i])
