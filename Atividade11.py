#11. A Fila da Cantina Interativa:  Crie a lista fila = ["Ana", "Pedro", "João"]. Use input() para perguntar o nome de um novo aluno que chegou e coloque-o no final da fila com .append(). Em seguida, atenda o primeiro da fila usando .pop(0), mostrando quem saiu para lanchar e como a fila ficou.
fila = ["Ana", "Pedro", "João"]

novo_aluno = input("Digite o nome do novo aluno que chegou: ")
fila.append(novo_aluno)

atendido = fila.pop(0)
print(f"{atendido} saiu para lanchar.")
print("Fila atual:", fila)