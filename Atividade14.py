#14.  Carrinho de Compras Dinâmico:  Comece com uma lista vazia carrinho = []. Crie um laço while True: que peça o nome de um produto ao usuário; se ele digitar "fim", encerre o loop com break, senão adicione o produto com .append(). Ao final, use um laço for para listar todos os itens comprados. 
carrinho = []

while True:
    produto = input('Digite o nome do produto (ou "fim" para encerrar): ')
    if produto.lower() == "fim":
        break
    carrinho.append(produto)

print("\nItens comprados:")
for item in carrinho:
    print(f"- {item}")