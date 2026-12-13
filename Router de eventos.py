print("=== ROUTER DE EVENTOS ===")

evento = ("sensor_temp", "ativo", 85.4)

match evento:

    case ("sensor_temp", "ativo", valor) if valor >= 80:
        print("ALARME CRÍTICO!")
        print("Temperatura muito elevada:", valor)

    case ("sensor_temp", "ativo", valor) if valor >= 60:
        print("AVISO PREVENTIVO!")
        print("Temperatura elevada:", valor)

    case ("sensor_temp", "ativo", valor):
        print("REGISTO NORMAL")
        print("Temperatura:", valor)

    case ("porta", "aberta", valor) if valor == 1:
        print("ALARME!")
        print("Porta aberta.")

    case ("porta", "fechada", valor):
        print("REGISTO NORMAL")
        print("Porta fechada.")

    case _:
        print("Evento desconhecido ou inválido.")