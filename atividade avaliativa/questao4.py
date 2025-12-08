'''4ª Questão: Vetor / Array (Lista em Python) 

Dado o vetor (ou lista em Python) de temperaturas: temperaturas = [28.5, 30.1, 26.9, 31.8, 27.5, 29.3, 32.0, 25.8]. 

Crie um programa em Python que: 
Declare a lista temperaturas com os valores fornecidos. 
Percorra a lista usando um laço de repetição. 
Conte quantos dias tiveram uma temperatura acima da média de 29.0°C. 
Imprima a lista original de temperaturas. 
Imprima o número total de dias que tiveram a temperatura acima de 29.0°C. '''

temperaturas = [28.5, 30.1, 26.9, 31.8, 27.5, 29.3, 32.0, 25.8]
media=29.0
dias_acima_media=0

for i in temperaturas:
    if i > media:
        dias_acima_media+=1


print(f"A lista de temperaturas é:{temperaturas}.")
print(f"O número total de dias com a temperatura acima da média é de {dias_acima_media}.")
