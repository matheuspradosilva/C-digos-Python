'''Você foi contratado por uma loja de eletrônicos para desenvolver um módulo do sistema de vendas. A loja oferece condições especiais de pagamento, mas precisa calcular
automaticamente o valor das parcelas com base na quantidade de vezes que o cliente deseja dividir a compra. 

A política financeira da empresa define que compras parceladas em até 4 vezes são isentas de juros. Para parcelamentos acima de 4 vezes, é aplicada uma taxa de juros sobre o valor
total do produto, conforme a tabela abaixo: 

1x até 4x 

0% (Sem juros) 

5x até 8x 

6% de acréscimo sobre o valor total 

9x até 12x 

12% de acréscimo sobre o valor total 

Objetivo: 

Crie um script em Python que contenha uma função chamada calcular_parcelamento. 

Requisitos Técnicos: 

A função deve receber dois parâmetros: 
valor_produto (float): O preço original do produto. 
qtd_parcelas (int): A quantidade de parcelas desejada. 
A função deve verificar em qual faixa de juros a quantidade de parcelas se encaixa (use a tabela acima). 
A função deve calcular: 
O valor final do produto (com o acréscimo, se houver). 
O valor de cada parcela. 
A função deve exibir na tela uma mensagem formatada informando o valor original, a taxa aplicada, o valor final e o valor da parcela. 
Caso o usuário insira uma quantidade de parcelas inválida (menor que 1 ou maior que 12), a função deve exibir um erro. '''


def calcular_parcelamento(valor, parcelas):
    print()
    if parcelas < 1 or parcelas > 12:
        print("Quantidade de parcelas inválida.")
        parcelas = int(input("Informe a quantidade de parcelas: "))
        calcular_parcelamento(valor,parcelas)
    elif parcelas >= 1 and parcelas <= 4:
        valor_da_parcela = valor / parcelas
        print(f"O produto custa R$ {valor:.2f}")
        print(f"A taxa aplicada é de 0% (Sem juros)")
        print(f"O produto saíra por R$ {valor:.2f}")
        print(f"As parcelas serão de {parcelas}x de {valor_da_parcela:.2f}")
    elif parcelas >= 5 and parcelas <= 8:
        valor_com_juros = valor * 1.06
        valor_da_parcela = valor_com_juros / parcelas
        print(f"O produto custa R$ {valor:.2f}")
        print(f"A taxa aplicada é de 6%")
        print(f"O produto saíra por R$ {valor_com_juros:.2f}")
        print(f"As parcelas serão de {parcelas}x de {valor_da_parcela:.2f}")
    elif parcelas >= 9 and parcelas <= 12:
        valor_com_juros = valor * 1.12
        valor_da_parcela = valor_com_juros / parcelas
        print(f"O produto custa R$ {valor:.2f}")
        print(f"A taxa aplicada é de 12%")
        print(f"O produto saíra por R$ {valor_com_juros:.2f}")
        print(f"As parcelas serão de {parcelas}x de R$ {valor_da_parcela:.2f}")

valor = float(input("Informe o valor do produto: "))
parcelas = int(input("Informe a quantidade de parcelas: "))
calcular_parcelamento(valor, parcelas)