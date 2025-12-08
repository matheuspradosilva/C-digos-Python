#Crie um programa com o seu top 3 músicas favoritas, e imprima essa lista
musicas=["2 Destinos","Meu sonho","Bar de Narguilé"]
#              0           1             2

print("Top 1:",musicas[2])
print("Top 2:",musicas[1])
print("Top 3:",musicas[0])

#Agora em um top 5

musicas.append("Sexta-Feira")
musicas.append("Automotivo Patolino")
print(musicas)

#Agora a Música favorita

print(musicas[4])

musicas.insert(5,"Deixe-me ir")
print(musicas)