saldo = 500

while saldo > 0:
    valor = float(input("Digite o valor a ser sacado: "))

    if valor > saldo:
        print("Saldo insuficiente. Tente novamente.")

    else:    
        saldo -= valor
        print(f"Saque realizado com sucesso. Saldo restante: {saldo:.2f}")