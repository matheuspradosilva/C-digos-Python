#Tendo como dados de entrada um arquivo em Gigabytes, construa um algoritmo que faça a conversão para Megabytes e Kilobytes, usando as seguintes fórmulas: 
Giga=float(input("Informe a quantidade de gigabytes:"))
Mega=Giga*1024
Kilo=Giga*1024*2
print("Convertido em megabytes dá:",Mega,"megabytes")
print("Convertido em kilobytes dá:",Kilo,"kilobytes")