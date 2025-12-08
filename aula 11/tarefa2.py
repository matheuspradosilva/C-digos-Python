'''Crie um programa que peça ao usuário para digitar uma senha.
A senha correta deve ser "senac123".
Enquanto o usuário digitar a senha incorreta, o programa deve exibir "Senha inválida, tente novamente."
Quando a senha estiver correta, exiba "Acesso liberado!" 

Desafio extra:
Adicione um contador de tentativas e bloqueie o acesso após 3 tentativas erradas.'''

senha_correta="senac123"
senha=input("Informe sua senha: ")
#Sem quantidade de tentativas:
'''while senha!=senha_correta:
    senha=input("Senha inválida, tente novamente:")'''
#Com 3 tentativas
tentativas=0
while tentativas<2:
    senha=input("Senha inválida, tente novamente:")
    if senha==senha_correta:
        print("Acesso liberado!")
        break
    else:
        tentativas+=1
if tentativas>=2:
    print("Acesso bloqueado por quantidade de tentativas!")