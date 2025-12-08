tamanho=float(input("informe o tamanho do arquivo (MB):"))
velocidade_link=int(input("informe a velocidade do seu link de internet:"))
tamanho_em_Mbits=tamanho*8
tempo_em_segundo=tamanho_em_Mbits/velocidade_link
tempo_em_minutos=tempo_em_segundo/60
print("Para baixar um arquivo de",tamanho,"MB, você irá precisar aguardar",tempo_em_minutos,"minutos")