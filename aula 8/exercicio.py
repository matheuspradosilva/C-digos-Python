#Faça uma lista com 5 números, imprima o número(um por vez) e fale se ele é positivo ou negativo.

números=[111,-2,7,-6,10]

for num in números:
    if num>=0:
        print(f"O número {num} é positivo.")
    else:
        print(f"O número {num} é negativo.")