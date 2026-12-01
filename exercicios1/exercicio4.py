"""
4) Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)
Exemplo:
Entrada: 10 * 2
Saída esperada: 10 * 2 = 20
"""

operador = input("Qual operação gostaria de realizar? (+, -, /, *)")
numero1 = int(input("Informe o primeiro valor: "))
numero2 = int(input("Informe o segundo valor: "))

match operador:
    case '+':
        soma = numero1 + numero2
        print(f"O resultado da soma é {soma}")
    case '-':
        subtracao = numero1 - numero2
        print(f"O resultado da subtração é {subtracao}")
    case '*':
        multiplicacao = numero1 * numero2
        print(f"O resultado da multiplicação é {multiplicacao}")
    case '/':
        if (numero2 == 0):
            print("Divisão por 0 não pode ser realizada.")
        else:
            divisao = numero1 / numero2
            print(f"O resultado da divisão é {divisao}")