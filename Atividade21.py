#21.  Cardápio da Cantina com Centavos (Array 'f'):  Crie precos = array('f', [5.50, 3.25, 12.00, 7.80]) usando ponto decimal. Peça o código do lanche (0 a 3) e o valor em dinheiro que o aluno tem. Use if/else para calcular o troco ou avisar quanto dinheiro falta. 
from array import array

precos = array('f', [5.50, 3.25, 12.00, 7.80])

for i, preco in enumerate(precos):
    print(f"{i} - R$ {preco:.2f}")

codigo = int(input("Digite o código do lanche (0 a 3): "))
dinheiro = float(input("Digite o valor em dinheiro que você tem: "))

valor_lanche = precos[codigo]

if dinheiro >= valor_lanche:
    troco = dinheiro - valor_lanche
    print(f"Compra realizada! Troco: R$ {troco:.2f}")
else:
    falta = valor_lanche - dinheiro
    print(f"Dinheiro insuficiente! Faltam R$ {falta:.2f}")