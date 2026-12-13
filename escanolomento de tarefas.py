print("=== ESCALONAMENTO DE TAREFAS CPU ===")

tarefa1 = {
    "id": "T1",
    "prioridade": 2,
    "tempo_cpu": 10,
    "tipo": "sistema"
}

tarefa2 = {
    "id": "T2",
    "prioridade": 3,
    "tempo_cpu": 8,
    "tipo": "interativo"
}

def nivel(tarefa):
    match tarefa:
        case {"tipo": "sistema"}:
            return 1
        case {"tipo": "interativo"}:
            return 2
        case {"tipo": "background"}:
            return 3
        case _:
            return 4

def quantum(tarefa):
    match tarefa:
        case {"tipo": "sistema"}:
            return 4
        case {"tipo": "interativo"}:
            return 2
        case {"tipo": "background"}:
            return 1
        case _:
            return 0

def comparar(a, b):

    if nivel(a) < nivel(b):
        return a

    elif nivel(a) > nivel(b):
        return b

    elif a["prioridade"] < b["prioridade"]:
        return a

    elif a["prioridade"] > b["prioridade"]:
        return b

    elif a["tempo_cpu"] <= b["tempo_cpu"]:
        return a

    else:
        return b

# A tarefa 1 está em execução.
# A tarefa 2 acabou de chegar.

primeira = comparar(tarefa1, tarefa2)

if primeira["id"] == tarefa2["id"]:
    preempcao = True
else:
    preempcao = False

print("\n=== RESULTADO ===")
print("Tarefa escolhida:", primeira["id"])
print("Tipo:", primeira["tipo"])
print("Preempção:", preempcao)
print("Quantum:", quantum(primeira), "segundos")