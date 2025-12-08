nomes= ["Adriel","Lucas","Deysi","Arthur","Ana Célia","Rosicleia","João Victor","Sofia","Leandro","Alange","Taís","Mikaele","Guilherme","Jam","Claudia"] # Colchete[] cria uma lista
        #   0       1       2        3         4           5           6           7        8        9       10       11        12        13      14
print(nomes)

#Print de um item específico
nomes[4]="Ana Célia"
print(nomes[4])

#Adicionar itens a lista
nomes.append("Matheus Moreira") #.append adiciona no final
nomes.append("Mateus Soares")
nomes.append("Ygor")
nomes.append("Ana Clara")
nomes.append("Carlos Alexandre")

nomes.insert(2,"Matheus Moreira") #.insert adiciona um item em uma posição específica 

#Remover itens da lista
nomes.remove("Matheus Moreira") #Remove o primeiro item da lista
nomes.pop(2) #Remove o último item se não especificado, e se especificado remove o item especificado
#tamanho da lista
len(nomes)
print(len(nomes))
print(nomes)