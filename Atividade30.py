#30.  O DESAFIO DO CHEFÃO (A Loja da Taverna):  Crie um sistema completo que integre todos os organizadores em um único código: ○  Uma variável fixa OURO_INICIAL = 100. ○  Uma tupla heroi = ("Aventureiro", "Guilda de Bronze"). ○  Uma lista padronizada produtos = ["Espada de Aço", "Escudo", "Poção de Vida"] pareada com um array precos = array('f', [45.50, 30.00, 15.25]). ○  Uma lista vazia mochila = []. ○  Um laço while que mostre o catálogo com índices e preços, pergunte qual item o jogador deseja comprar (ou -1 para sair), verifique com if/else se o ouro atual é suficiente, desconte o preço, adicione o item na mochila com .append() e, ao sair, imprima a ficha completa do herói, os itens comprados e o ouro restante. 
from array import array

OURO_INICIAL = 100.0
heroi = ("Aventureiro", "Guilda de Bronze")

produtos = ["Espada de Aço", "Escudo", "Poção de Vida"]
precos = array('f', [45.50, 30.00, 15.25])

mochila = []
ouro_atual = OURO_INICIAL

while True:
    print(f"\n=== Loja da Taverna | Ouro atual: {ouro_atual:.2f} ===")
    for i in range(len(produtos)):
        print(f"[{i}] {produtos[i]} - {precos[i]:.2f} moedas de ouro")
    print("[-1] Sair da loja")

    escolha = int(input("Escolha o código do item para comprar (ou -1 para sair): "))

    if escolha == -1:
        break
    elif 0 <= escolha < len(produtos):
        preco_item = float(precos[escolha])
        if ouro_atual >= preco_item:
            ouro_atual -= preco_item
            mochila.append(produtos[escolha])
            print(f"Você comprou '{produtos[escolha]}' por {preco_item:.2f} de ouro!")
        else:
            print("Ouro insuficiente para comprar este item.")
    else:
        print("Código inválido. Escolha um índice do catálogo ou -1.")

nome_heroi, guilda = heroi
print("\n=== Resumo Final do Herói ===")
print(f"Herói: {nome_heroi}")
print(f"Guilda: {guilda}")
print(f"Itens na mochila: {mochila if mochila else 'Nenhum item comprado'}")
print(f"Ouro restante: {ouro_atual:.2f}")