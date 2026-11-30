#23.  Cronômetro de Corrida (Array 'f' com Variáveis):  Peça o tempo (em segundos, float) de 3 voltas de um carro na pista, armazene em variáveis separadas e depois coloque-as dentro de tempos = array('f', [...]). Percorra o array exibindo cada tempo formatado com duas casas decimais (:.2f). 
from array import array

volta1 = float(input("Digite o tempo da 1ª volta (em segundos): "))
volta2 = float(input("Digite o tempo da 2ª volta (em segundos): "))
volta3 = float(input("Digite o tempo da 3ª volta (em segundos): "))

tempos = array('f', [volta1, volta2, volta3])

for i, tempo in enumerate(tempos, start=1):
    print(f"Volta {i}: {tempo:.2f}s")