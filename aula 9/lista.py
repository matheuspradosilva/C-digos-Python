#Cria uma lista, mandando o usuário informar o tamanho da lista e os números da lista.

numeros=[]
quantidade=int(input("Quantos números voçê gostaria de adicionar a lista?"))
for i in range(quantidade):
    numeros.append(int(input("Informe um número:")))
print(numeros)