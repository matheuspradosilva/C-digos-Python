# Desenvolva um programa em Python para ordenar 3 valores numéricos inseridos pelo usuário, em ordem crescente.

def classificar_envolvimento():
    perguntas = [
        "Você estava na cena do crime no momento da ocorrência? (Sim/Não): ",
        "Você teve contato com a vítima no dia do crime? (Sim/Não): ",
        "Você é amigo ou conhecido da vítima? (Sim/Não): ",
        "Você tinha alguma desavença, rancor ou motivo de discórdia com a vítima? (Sim/Não): ",
        "Você mora próximo (em um raio de 500 metros) da vítima? (Sim/Não): ",
        "Você foi visto com uma arma na cena do crime ou em suas imediações no momento do crime? (Sim/Não): "
    ]

    respostas_positivas = 0

    for pergunta in perguntas:
        resposta = input(pergunta).strip().lower()
        while resposta not in ['sim', 'nao', 'não']:
            print("Resposta inválida. Por favor responda apenas com 'Sim' ou 'Não'.")
            resposta = input(pergunta).strip().lower()
        if resposta == 'sim':
            respostas_positivas += 1

    if respostas_positivas <= 1:
        classificacao = "Inocente"
    elif 2 <= respostas_positivas <= 3:
        classificacao = "Suspeito"
    else:
        classificacao = "Culpado"

    print(f"Classificação final: {classificacao}")

# Executa a classificação
classificar_envolvimento()
