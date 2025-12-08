#Pesquise um valor em uma matriz
#Tarefa:Ler uma Matriz 5x5 e um valor X da entrada do usuário
#Objetivo: Pesquise o valor X na matriz e exiba sua localização (Linha e coluna) se encontrado, ou uma mensagem "Não encontrado" se não tiver presente.

matriz=[[2,1,0,1,53],
        [1,3,1,4,0],
        [54,0,2,0],
        [4,2,1,1,0],
        [1,1,2,3,0]]
encontrado=0
x=int(input("Qual é o valor procurado?"))


for i in range(5):
    for j in range(5):
        if matriz[i][j] == x:
            print("NÚMERO ENCONTRADO.")
            encontrado=1
            print(f"{x} está na posição {i},{j}.")
if encontrado==0:
    print("Não encontrado!")

