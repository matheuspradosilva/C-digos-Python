'''3ª Questão: Laço de Repetição 

Desenvolva um programa em Python que utilize um laço de repetição (for ou while) para somar todos os números ímpares contidos no intervalo de 15 a 45 (incluindo o 15 e o 45). 

O programa deve: 
Inicializar uma variável acumuladora para a soma. 
Percorrer o intervalo especificado. 
Dentro do laço, verificar se o número atual é ímpar. 
Se for ímpar, adicioná-lo à variável acumuladora. 
Ao final do laço, imprimir o valor total da soma dos números ímpares. '''

numeros=[15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45]
acumuladora=0

for i in numeros:
    if i%2 !=0:
        acumuladora+=i
print(f"A soma total dos números ímpares da lista é de:{acumuladora}.")





        
