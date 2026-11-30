#15.  Consumo de Itens na Batalha:  Crie inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]. Mostre a lista na tela, peça ao jogador para digitar o número do índice (0 a 3) do item que deseja usar, remova-o com .pop(indice) e exiba o item consumido e o que restou no inventário. 
inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]

print("Inventário atual:")
for i, item in enumerate(inventario):
    print(f"{i} - {item}")

indice = int(input("Digite o número do índice (0 a 3) do item que deseja usar: "))

item_consumido = inventario.pop(indice)
print(f"\nVocê consumiu: {item_consumido}")
print("Itens restantes no inventário:", inventario)