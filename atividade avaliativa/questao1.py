'''1ª Questão: Declaração de Variáveis e Operadores Aritméticos 

Em um sistema de cálculo de preço, você precisa calcular o custo total de um produto após a aplicação de um imposto fixo. O imposto (Imposto) corresponde a 18% do preço 
de custo (Custo) do produto. 
Escreva o código em Python necessário para:
1-Declarar uma variável Custo com o valor inicial de R$4500.00. 
2-Calcular e armazenar na variável Imposto o valor de 18% de Custo. 
3-Calcular o Custo_Total_Com_Imposto do produto (Custo + Imposto). 
4-Imprimir o Custo_Total_Com_Imposto no console, com uma mensagem informativa. 
'''

Custo=4500
imposto=0.18
valor_imposto=Custo*imposto
Custo_Total_Com_Imposto=(Custo+valor_imposto)
print(f"O valor total do produto com imposto é de {Custo_Total_Com_Imposto} R$.")