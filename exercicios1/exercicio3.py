"""
3) Escreva um programa que encontre o valor máximo entre 2 números
Exemplo:
Entrada:

Digite um número: 2
Digite outro número: 1

Saída:

O número 2 é maior que o número 1
"""

numero1 = int(input("Informe um valor: "))
numero2 = int(input("Informe mais outro para comparar: "))

"""
if (numero1 > numero2):
    print(f"{numero1} é maior do que {numero2}.")
else:
    print(f"{numero2} é maior do que {numero1}.")
"""

maior = numero1 if (numero1 > numero2) else numero2

print(f"O maior número entre os dois é {maior}")