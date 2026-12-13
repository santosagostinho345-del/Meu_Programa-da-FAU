print("=== DIAGNÓSTICO DE REDE ===")

latencia = float(input("Latência média (ms): "))
jitter = float(input("Jitter (ms): "))
perda = float(input("Perda de pacotes (%): "))

if latencia < 0 or jitter < 0 or perda < 0 or perda > 100:
    print("Valores inválidos!")

elif perda > 5 or latencia > 200 or jitter > 50:
    print("Qualidade da rede: CRÍTICA")

elif perda > 2 or latencia > 100 or jitter > 20:
    print("Qualidade da rede: INSTÁVEL")

elif latencia <= 50 and jitter <= 10 and perda <= 1:
    print("Qualidade da rede: EXCELENTE")

else:
    print("Qualidade da rede: ESTÁVEL")