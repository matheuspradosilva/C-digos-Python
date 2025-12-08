'''Faça um programa que receba a temperatura média de cada mês do ano e calcule a média anual das temperaturas e mostre todas as temperaturas acima da média anual, e em que mês
elas ocorreram (mostrar o mês por extenso: 1- Janeiro, 2- Fvereiro,...)'''

#Lista com nome dos meses e temperatura

meses=["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outrubro","Novembro","Dezembro"]
temperaturas=[]
soma_temperaturas=0

for i in range(12):
    temperaturas.append(float(input(f"Informe a temperatura do mês {i+1}: ")))
    soma_temperaturas+=temperaturas[i]
media_anual=soma_temperaturas/12
for i in range(12):
    if temperaturas[i]>media_anual:
        print(f"{i+1} - {meses[i]} - {temperaturas[i]} C")
