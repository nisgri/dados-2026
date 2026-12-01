#1) Leia um número e retorne como resposta se ele é positivo, negativo ou zero.

numero = float(input("Digite um valor: "))

if (numero > 0):
    print("O valor é positivo.")
elif (numero < 0):
    print("O valor é negativo.")
else:
    print("O valor é zero.")