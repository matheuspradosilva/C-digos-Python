'''5ª Questão: Matriz / Array Bidimensional (Lista de listas em Python) 

Considere a seguinte matriz 3 x 3 (representada como uma lista de listas em Python) que armazena as vendas de 3 vendedores (linhas) ao longo de 3 meses (colunas): 

 

vendas = [ 

    [1200, 1500, 1000],  # Vendedor A 

    [2100, 1900, 2500],  # Vendedor B 

    [900, 1400, 1100]    # Vendedor C 

] 

Crie um programa em Python que utilize laços de repetição aninhados para: 
Percorrer todos os elementos da matriz. 
Calcular a venda total da empresa (soma de todos os valores da matriz). 
Calcular a venda total do Vendedor B (soma dos elementos da segunda linha). 
Imprimir o valor da venda total da empresa. 
Imprimir o valor da venda total do Vendedor B. '''

vendas = [ 

    [1200, 1500, 1000],  # Vendedor A 

    [2100, 1900, 2500],  # Vendedor B 

    [900, 1400, 1100]    # Vendedor C 

] 

venda_total_empresa=0
vendedor_B=0

for linha in vendas:
    for valor in linha:
        venda_total_empresa+=valor
print(f"O valor total da empresa é de:{venda_total_empresa} R$.")

for valor in vendas[1]:
    vendedor_B+=valor
print(f"O vendedor B vendeu:{vendedor_B} R$.")


