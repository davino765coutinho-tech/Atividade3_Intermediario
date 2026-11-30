#13.  Porteiro do Corujão (in e len()):  Crie uma lista com o nome de 5 amigos convidados para uma noite de jogos. Peça ao usuário para digitar um nome e use if nome in convidados: para responder se a entrada está liberada ou barrada, exibindo também o total de convidados com len(). 
convidados = ["Lucas", "Marina", "Rafael", "Beatriz", "Thiago"]

nome = input("Digite o nome para conferir na lista: ")

if nome in convidados:
    print(f"Entrada liberada! Bem-vindo(a), {nome}.")
else:
    print(f"Entrada barrada! {nome} não está na lista.")

print(f"Total de convidados na lista: {len(convidados)}")