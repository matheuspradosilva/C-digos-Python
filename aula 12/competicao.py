'''Em uma competição de salto em distância cada atleta tem direito a cinco saltos. O resultado do atleta será determinado pela média dos cinco valores resultantes. Você deve fazer 
um programa que receba o nome e as cinco distâncias alcançadas pelo atleta em seus saltos e depois informe o nome, os saltos e a média dos saltos. O programa deve ser encerrado
quando não for informado o nome do atleta. A saída do programa deve ser conforme o exemplo abaixo:
Atleta: Rodrigo Curvêllo

1 Salto: 6.5 m
2 Salto: 6.1 m
3 Salto: 6.2 m
4 Salto: 5.4 m
5 Salto: 5.3 m

Resultado final:
Atleta: Rodrigo Curvêllo
Saltos: 6.5  6.1  6.2  5.4  5.3
Média dos saltos: 5.9 m'''

#Separar

nome=" "
saltos=[]
soma_saltos=0

while nome!="":
    nome=input("Atleta:")
    if nome!="":
        for i in range(5):
            saltos.append(float(input(f"{i+1}º salto:")))
            soma_saltos+=saltos[i]
        media=soma_saltos/5

#Adicionar os saltos a lista/vetor

print(f"Nome do atleta:{nome}")
print(f"Salto 1:{saltos[1]} m")
print(f"Salto 2:{saltos[2]} m")
print(f"Salto 3:{saltos[3]} m")
print(f"Salto 4:{saltos[4]} m")
print(f"Salto 5:{saltos[5]} m")
print(f"Média dos saltos:{media} m")

