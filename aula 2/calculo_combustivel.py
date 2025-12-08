distancia=float(input("informe a distância percorrida:"))
consumo=float(input("informe o consumo do seu veículo:"))
combustivel= 6.48
custo_total=distancia/consumo*combustivel
litros_gastos=distancia/consumo
print("O custo total foi de:",custo_total,"R$"," E os litros gastos no total é de:", litros_gastos,"L")