#29.  Placar do Torneio de Robótica:  Crie uma tupla imutável equipes = ("Titãs", "Fênix", "Dragões") e um array pontos = array('i', [0, 0, 0]). Durante 2 rodadas (for), peça a pontuação obtida por cada equipe e some no índice correspondente do array (pontos[i] += valor). No final, exiba o placar oficial. 
from array import array

equipes = ("Titãs", "Fênix", "Dragões")
pontos = array('i', [0, 0, 0])

for rodada in range(2):
    print(f"\n--- Rodada {rodada + 1} ---")
    for i in range(len(equipes)):
        valor = int(input(f"Pontuação da equipe {equipes[i]}: "))
        pontos[i] += valor

print("\n=== Placar Oficial ===")
for i in range(len(equipes)):
    print(f"{equipes[i]}: {pontos[i]} pontos")