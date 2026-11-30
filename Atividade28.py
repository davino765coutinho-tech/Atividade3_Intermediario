#28.  Gestor de Fila de Atendimento (Menu em while):  Crie um programa com fila = [] e um menu while True: com as opções: 1 - Adicionar pessoa (.append), 2 - Chamar próximo (.pop(0)), 3 - Mostrar fila, 4 - Sair. Antes de usar .pop(0), verifique com if len(fila) > 0: para evitar que o programa quebre se a fila estiver vazia. 
fila = []

while True:
    print("\n--- Menu de Atendimento ---")
    print("1 - Adicionar pessoa")
    print("2 - Chamar próximo")
    print("3 - Mostrar fila")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        pessoa = input("Nome da pessoa: ")
        fila.append(pessoa)
        print(f"{pessoa} entrou na fila.")
    elif opcao == "2":
        if len(fila) > 0:
            proximo = fila.pop(0)
            print(f"Chamando próximo: {proximo}")
        else:
            print("A fila está vazia. Ninguém para chamar.")
    elif opcao == "3":
        print("Fila atual:", fila)
    elif opcao == "4":
        print("Encerrando o gestor de fila.")
        break
    else:
        print("Opção inválida. Tente novamente.")