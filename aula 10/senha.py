#Crie um programa para saber se a senha está correta. A senha correta é "senac123", peça ao usuário que digite a senha e se ela estiver errada, peça que ele digite de novo, se estiver correta, imprima "Senha correta"

senha=input("Informe a senha:")
while senha!="senac123":
    senha=input("Senha incorreta, digite novamente:")

print("Senha correta.")