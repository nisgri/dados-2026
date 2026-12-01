peso = float(input("Informe o seu peso: "))
altura = float(input("Informe a sua altura: "))

imc = peso / (altura ** 2)

if (imc < 18.6):
    print("Abaixo do peso normal.")
elif (imc > 18.4 and imc < 25):
    print("Peso normal.")
elif (imc > 24.9 and imc < 30):
    print("Obesidade classe I.")
elif (imc > 34.9 and imc < 40):
    print("Obesidade classe II.")
else:
    print("Obesidade classe III.")