#22.  Unindo Baús na Cartela (Array com Variáveis):  Peça via input() o dano de 3 ataques consecutivos (convertidos para int()), guarde cada um em uma variável (golpe1, golpe2, golpe3), organize todos dentro de danos = array('i', [golpe1, golpe2, golpe3]) e use um for para somar e exibir o dano total do combo. 
from array import array

golpe1 = int(input("Digite o dano do 1º ataque: "))
golpe2 = int(input("Digite o dano do 2º ataque: "))
golpe3 = int(input("Digite o dano do 3º ataque: "))

danos = array('i', [golpe1, golpe2, golpe3])

dano_total = 0
for dano in danos:
    dano_total += dano

print(f"Dano total do combo: {dano_total}")