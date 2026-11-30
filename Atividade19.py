#19.  Simulador de Cadeado (Testando o TypeError):  Crie a tupla servidor = ("192.168.0.1", 8080, "Brasil"). Exiba os dados na tela, escreva em um comentário # servidor[1] = 9090 explicando por que o Python não permite alterar apenas a porta, e crie uma nova tupla chamada servidor_atualizado caso precise mudar a porta para 9090. 
servidor = ("192.168.0.1", 8080, "Brasil")

print(f"IP: {servidor[0]} | Porta: {servidor[1]} | Região: {servidor[2]}")

# servidor[1] = 9090
# O código acima gera TypeError: 'tuple' object does not support item assignment,
# pois tuplas são imutáveis em Python e não permitem modificar elementos após a criação.

servidor_atualizado = (servidor[0], 9090, servidor[2])
print("Servidor atualizado:", servidor_atualizado)