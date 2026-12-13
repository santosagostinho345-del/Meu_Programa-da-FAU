print("=== TARIFÁRIO ELÉTRICO ===")

consumo = float(input("Consumo mensal (kWh): "))
tipo = input("Tipo de cliente (R/C/I): ").upper()
ponta = input("Horário de ponta? (S/N): ").upper()

if consumo < 0:
    print("Consumo inválido!")

elif tipo not in ["R", "C", "I"]:
    print("Tipo de cliente inválido!")

elif ponta not in ["S", "N"]:
    print("Opção de horário inválida!")

else:
    if tipo == "R":
        tarifa = 50
    elif tipo == "C":
        tarifa = 80
    else:
        tarifa = 65

    valor = consumo * tarifa

    if ponta == "S":
        if not (tipo == "R" and consumo < 150):
            valor += valor * 0.15

    if consumo > 500:
        valor += 2500

    print("\n=== RESULTADO ===")
    print("Consumo:", consumo, "kWh")
    print("Tarifa base:", tarifa, "Kz")
    print("Total a pagar:", valor, "Kz")