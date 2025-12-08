'''2ª Questão: Estruturas Condicionais e Operadores Lógicos 

Em um sistema de acesso, um usuário só pode entrar se atender a duas condições: 
Possuir um nível de acesso (nivel_acesso) igual a 'Administrador' OU ser um usuário 'Premium'. 
Ter uma pontuação (pontuacao) estritamente maior que 750. 

Você deve escrever um bloco de código Python que: 
Solicite e receba do usuário, através da função input(), o valor para o nivel_acesso. 
Solicite e receba do usuário, através da função input(), o valor para a pontuacao (Lembre-se de converter para o tipo numérico adequado). 
Utilize estruturas condicionais (if/elif/else) e operadores lógicos (and, or) para verificar se o usuário pode acessar o sistema. 
O programa deve imprimir uma das seguintes mensagens, dependendo das condições: 
Se o usuário puder acessar: "Acesso Liberado. Bem-vindo(a)!" 
Se o usuário não atender à condição de pontuação: "Acesso Negado: Pontuação insuficiente." 
Se o usuário não atender à condição de nível: "Acesso Negado: Nível de acesso não autorizado." '''

# nivel de acesso = Administrador, Premium ou ter pontuaçao maior que 750

nivel_acesso=input("Insira seu nível de acesso(Usuário/Usuário Premium/Administrador):")
pontuação=int(input("Insira a sua pontuação:"))

if (nivel_acesso=="Usuário Premium" or nivel_acesso=="Administrador" and pontuação < 750) :
    print("Acesso Liberado. Bem-vindo(a)!")
elif (nivel_acesso=="Usuário Premium" or nivel_acesso=="Administrador") and pontuação > 750 :
    print("Acesso Negado: Pontuação insuficiente.")
else:
    print("Acesso Negado: Nível de acesso não autorizado.")