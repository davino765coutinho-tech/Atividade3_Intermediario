#20.  Placar do Fliperama (Array 'i'):  Importe o módulo array (from array import array) e crie placares = array('i', [150, 320, 480, 900]). Peça uma nova pontuação inteira ao jogador, adicione ao final do array com .append() e exiba todas as pontuações registradas. 
from array import array

placares = array('i', [150, 320, 480, 900])

nova_pontuacao = int(input("Digite a nova pontuação inteira: "))
placares.append(nova_pontuacao)

print("Pontuações registradas:", list(placares))