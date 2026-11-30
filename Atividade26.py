#26.  Radar de Velocidade da Pista:  Defina uma constante  LIMITE_VELOCIDADE = 80 e um array registros = array('i', [65, 80, 95, 110, 72]). Percorra o array com um for e use if/elif/else para classificar cada veículo ("Dentro do limite", "Multa leve" até 100 km/h, ou "Multa grave" acima de 100 km/h). 
from array import array

LIMITE_VELOCIDADE = 80
registros = array('i', [65, 80, 95, 110, 72])

for velocidade in registros:
    if velocidade <= LIMITE_VELOCIDADE:
        classificacao = "Dentro do limite"
    elif velocidade <= 100:
        classificacao = "Multa leve"
    else:
        classificacao = "Multa grave"

    print(f"{velocidade} km/h -> {classificacao}")