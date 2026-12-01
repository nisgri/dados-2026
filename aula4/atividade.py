nome = input("Informe o nome do cliente: ")
saldo = float(input("Informe o saldo do cliente: "))
saque = float(input("Informe o valor do saque a ser realizado: "))

if (saque <= 0.0) :
    print("Valor de saque inválido.")
elif (saque > saldo):
    print("Valor de saldo insuficiente.")
else:
    saldo -= saque
    print(f"Saque realizado com sucesso.\nSeu saldo atual agora é R${saldo:.2f}.")
