#Verificador de Idade para Votação

idade = int(input("Digite sua idade: "))

if idade >= 18 and idade <= 69:
    print("Obrigatória")
elif (idade >= 16 and idade < 18) or (idade >= 70):
    print("Voto opcional")
elif idade < 16:
    print("Não pode votar")
else:
    print("Idade inválida")

#Par ou Ímpar

n = int(input("Digite um número inteiro: "))

if n % 2 == 0:
    print("Par")
else:
    print("Ímpar")

#Calculadora de Média e Situação

nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
media = (nota1 + nota2) / 2

if media >= 7:
    situacao = "Aprovado"
elif 5 <= media < 7:
    situacao = "Recuperação"
else:
    situacao = "Reprovado"

print(f"Média: {media:.2f} - Situação: {situacao}")

#Triângulos Geométricos

L1 = float(input("Lado 1: "))
L2 = float(input("Lado 2: "))
L3 = float(input("Lado 3: "))

if (L1 + L2 > L3) and (L1 + L3 > L2) and (L2 + L3 > L1):
    if L1 == L2 == L3:
        print("Equilátero")
    elif L1 == L2 or L1 == L3 or L2 == L3:
        print("Isósceles")
    else:
        print("Escaleno")
else:
    print("Não é um triângulo válido")

#Alistamento Militar

sexo = input("Sexo (M/F): ").upper()
altura = float(input("Altura em metros: "))

if sexo == 'M':
    if altura >= 1.70:
        print("Apta")
    else:
        print("Inapta")
elif sexo == 'F':
    if altura >= 1.60:
        print("Apta")
    else:
        print("Inapta")
else:
    print("Sexo inválido")

#Cálculo de Desconto em Compras

valor_total = float(input("Valor total da compra: "))
forma_pagamento = int(input("Forma de pagamento (1 - à vista, 2 - cartão, 3 - parcelado): "))

if forma_pagamento == 1:
    valor_final = valor_total * 0.9
elif forma_pagamento == 2:
    valor_final = valor_total
elif forma_pagamento == 3:
    valor_final = valor_total * 1.05
else:
    valor_final = valor_total
    print("Forma de pagamento inválida, valor padrão aplicado.")

print(f"Valor final a pagar: R${valor_final:.2f}")

#Classificação de Faixa Etária

idade = int(input("Digite sua idade: "))

if idade < 0:
    print("Idade inválida, insira um valor positivo.")
elif idade <= 12:
    print("Criança")
elif idade <= 17:
    print("Adolescente")
elif idade <= 25:
    print("Adulto Jovem")
elif idade <= 59:
    print("Adulto Pleno")
else:
    print("Idoso")

#Ano Bissexto

ano = int(input("Digite um ano: "))

if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
    print("Ano bissexto")
else:
    print("Ano não bissexto")

#Caixa Eletrônico - Saque

saldo = 1500.00
valor_saque = float(input("Valor do saque: "))

if valor_saque <= 0:
    print("Valor de saque inválido.")
elif valor_saque > saldo:
    print("Saldo insuficiente para esta operação.")
else:
    saldo -= valor_saque
    print(f"Saque realizado com sucesso! Novo saldo: R${saldo:.2f}")
