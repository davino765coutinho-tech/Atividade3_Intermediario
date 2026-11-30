#27.  Boletim Escolar Automatizado:  Crie um array vazio notas = array('f', []). Use um laço for de 4 voltas para pedir as notas bimestrais (float) e inseri-las no array. Depois, some todas as notas, calcule a média e exiba "Aprovado" (>= 7.0), "Recuperação" (>= 5.0) ou "Reprovado" (< 5.0). 
from array import array

notas = array('f', [])

for i in range(4):
    nota = float(input(f"Digite a {i + 1}ª nota bimestral: "))
    notas.append(nota)

soma = 0.0
for nota in notas:
    soma += nota

media = soma / len(notas)

if media >= 7.0:
    situacao = "Aprovado"
elif media >= 5.0:
    situacao = "Recuperação"
else:
    situacao = "Reprovado"

print(f"\nMédia final: {media:.2f} - Situação: {situacao}")