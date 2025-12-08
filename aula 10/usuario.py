#Faça um programa que leia um nome de usuário e a sua senha e não aceite a senha igual ao nome de usuário, mostrando uma mensagem de erro e voltando a pedir as informações.

usuario=input("Insira seu usuário:")
senha=input("Insira sua senha:")
while senha==usuario:
    print("Erro. A senha não pode ser igual ao nome de usuário.")
    senha=input("Informe sua senha:")
print("Cadastro realizado com sucesso!")