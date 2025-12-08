'''Faça um programa que leia e valide as seguintes informações:
    Nome:maior que 3 caracteres;
    Idade: entre 0 e 150;
    Salário: maior que 0;
    Estado civil: "S","C","V","D"'''

nome=input("Insira seu nome:")
idade=int(input("Insira sua idade:"))
salario=float(input("Insira seu salário:"))
estado_civil=input("Insira seu estado civil:")
while nome>3:
    print("Nome válido.")
while idade>=0:
 if idade<150:
    print("Idade válida")
if salario>0:
    print("Salário válido")
while estado_civil!=["S","C","V","D"]