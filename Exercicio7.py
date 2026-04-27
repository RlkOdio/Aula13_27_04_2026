saldo = 500.00

while True:
    print("\nMenu:")
    print("1 - Saque")
    print("2 - Depósito")
    print("3 - Saldo")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == '1':
        valor_saque = float(input("Digite o valor do saque: R$ "))
        if valor_saque > saldo:
            print("Saldo insuficiente para este saque.")
        elif valor_saque <= 0:
            print("Valor inválido para saque.")
        else:
            saldo -= valor_saque
            print(f"Saque de R$ {valor_saque:.2f} realizado com sucesso.")
    
    elif opcao == '2':
        valor_deposito = float(input("Digite o valor do depósito: R$ "))
        if valor_deposito <= 0:
            print("Valor inválido para depósito.")
        else:
            saldo += valor_deposito
            print(f"Depósito de R$ {valor_deposito:.2f} realizado com sucesso.")
    
    elif opcao == '3':
        print(f"Saldo atual: R$ {saldo:.2f}")
    
    elif opcao == '0':
        print("Saindo do sistema. Obrigado!")
        break
    
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")

