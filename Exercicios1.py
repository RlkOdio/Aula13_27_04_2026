senha = "4321"
tentativas = 3

while tentativas > 0:
    password = input(f"Digite sua senha ({tentativas} tentativas restantes): ")


    if password == senha:
        print ("Acesso liberado")
        break

    else:
        tentativas -= 1
        if tentativas == 0:
            print("Conta bloqueada")

        else:
            print("Senha incorreta!")



