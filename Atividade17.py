#17.  Distância no Mapa (Coordenadas):  Crie duas tuplas representando posições (x, y) em um mapa 2D: ponto_inicial = (10, 20) e bau_tesouro = (85, 140). Calcule a distância horizontal (bau_tesouro[0] - ponto_inicial[0]) e a vertical (bau_tesouro[1] - ponto_inicial[1]) e mostre quantos passos o herói precisa dar. 
ponto_inicial = (10, 20)
bau_tesouro = (85, 140)

distancia_horizontal = bau_tesouro[0] - ponto_inicial[0]
distancia_vertical = bau_tesouro[1] - ponto_inicial[1]

print(f"Distância horizontal: {distancia_horizontal} passos")
print(f"Distância vertical: {distancia_vertical} passos")