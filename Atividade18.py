#18.  Calendário Escolar Protegido:  Guarde os 5 dias úteis da semana em uma tupla dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta"). Peça para o usuário digitar um número de 1 a 5, converta para o índice correto (numero - 1) e exiba o dia correspondente. 
dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta")

numero = int(input("Digite um número de 1 a 5 para ver o dia de aula: "))
indice = numero - 1

print(f"Dia correspondente: {dias_aula[indice]}")