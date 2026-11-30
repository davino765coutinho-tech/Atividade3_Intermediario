#24.  Painel de Controles Arcade (Array 'u'):  Crie teclas = array('u', ['W', 'A', 'S', 'D']) e a lista direcoes = ["Cima", "Esquerda", "Baixo", "Direita"]. Use um laço for i in range(4): para imprimir na tela a relação completa (ex: Tecla W -> Mover para Cima). 
from array import array

teclas = array('u', ['W', 'A', 'S', 'D'])
direcoes = ["Cima", "Esquerda", "Baixo", "Direita"]

for i in range(4):
    print(f'"Tecla" {teclas[i]} -> "Mover para" {direcoes[i]}')