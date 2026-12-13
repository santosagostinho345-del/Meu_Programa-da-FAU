print("=== SEMÁFORO INTELIGENTE ===")

estado = input("Estado atual: ").upper()
fluxo = input("Fluxo de veículos (BAIXO/ALTO): ").upper()
emergencia = input("Existe veículo de emergência? (S/N): ").upper()

if emergencia not in ["S", "N"]:
    print("Informação de emergência inválida!")

elif fluxo not in ["BAIXO", "ALTO"]:
    print("Fluxo inválido!")

else:
    emergencia = emergencia == "S"

    match (estado, fluxo, emergencia):

        case (_, _, True):
            proximo = "VERDE"
            duracao = 30

        case ("VERDE", _, False):
            proximo = "AMARELO"
            duracao = 3

        case ("AMARELO", _, False):
            proximo = "VERMELHO"
            duracao = 30

        case ("VERMELHO", "ALTO", False):
            proximo = "VERDE"
            duracao = 45

        case ("VERMELHO", "BAIXO", False):
            proximo = "VERDE"
            duracao = 25

        case _:
            proximo = None
            duracao = 0

    if proximo:
        print("\n=== RESULTADO ===")
        print("Próximo estado:", proximo)
        print("Duração:", duracao, "segundos")
    else:
        print("Estado do semáforo inválido!")