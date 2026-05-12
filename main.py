temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]
sala_critica = None

for sala, registros in enumerate(temperaturas):
    critica = []
    soma = 0
    for temperatura in registros:
        soma += temperatura
        if temperatura >= 33:
            critica.append(temperatura)

    if sala_critica == None or len(critica)> sala_critica[1]:
        sala_critica = [sala, len(critica)]
    print(f"sala: {sala+ 1}, temperatura média: {soma / len(registros)}, criticas: {len(critica)} {f"({", ".join(map(str, critica))})" if len(critica)>0 else ""}")

print(f"Sala com maior risco: Sala {sala_critica[0]+1 } ({sala_critica[1]} registros criticos totais)")