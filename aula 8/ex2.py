#Altere o programa para mostrar a quantidade de números positivos e negativos.

números=[-7,-2,-7,-6,-1]
positivos=0
negativos=0

for num in números:
    if num>=0:
        positivos+=1
    else:
        negativos+=1
print(f"Nessa lista, temos {positivos} números positivos e {negativos} números negativos.")