#25.  Vetor de Fases e Estados (Lista Padronizada):  Como o array nativo não aceita palavras inteiras nem booleanos, crie duas listas homogêneas: fases = ["Floresta", "Caverna", "Castelo", "Vulcão"] e concluidas = [True, True, False, False]. Use um for com range(len(fases)) e um if/else para mostrar o status ("Concluída" ou "Bloqueada") de cada fase. 
fases = ["Floresta", "Caverna", "Castelo", "Vulcão"]
concluidas = [True, True, False, False]

for i in range(len(fases)):
    if concluidas[i]:
        status = "Concluída"
    else:
        status = "Bloqueada"
    print(f"{fases[i]}: {status}")