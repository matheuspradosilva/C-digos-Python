#Faça uma lista com as 4 notas bimestrais de um aluno, calcule sua média e apresente com a seguinte média e apresente com a seguinte formatação de mensagem:"A média das notas foi de:"

#Primeiro exemplo
n1=8
n2=7
n3=4
n4=5

media=(n1+n2+n3+n4)/4
print("A média das notas foi de:",media)

#Segundo exemplo

nota1=float(input("Insira a primeira nota:"))
nota2=float(input("Insira a segunda nota:"))
nota3=float(input("Insira a terceira nota:"))
nota4=float(input("Insira a quarta nota:"))

media2=(nota1+nota2+nota3+nota4)/4

print("A média das notas foi de:",media2)

#Terceiro exemplo

notas = [7.8,9.0,10.0,6.5]
#         0   1    2   3
media3 = (notas[0]+notas[1]+notas[2]+notas[3])/4
print("A média das notas foi de:",media3)
notas.pop()
notas2=[float(input("Informe a primeira nota:")),float(input("Informe a segunda nota:")),float(input("Informe a terceira nota:")),float(input("Informe a quarta nota:"))]
#                  0                                                 1                                         2                                       3                                              
media4=(notas2[0]+notas2[1]+notas2[2]+notas2[3])/4
print("A média das notas foi de:",media4)
