"""
8) Um motorista deseja colocar no seu tanque X reais de gasolina. Escreva um algoritmo para ler o preço do litro da gasolina e o valor do pagamento, e
exibir quantos litros ele conseguiu colocar no tanque.
"""

pago = float(input("Informe o valor pago para encher o tanque: R$"))
gas = float(input("Qual o valor base da gasolina? R$"))

consumo = pago / gas

print(f"A quantidade de litros de gasolina gastos foi de {consumo:.2f} L.")