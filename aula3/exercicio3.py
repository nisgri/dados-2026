idade = int(input("Informe sua idade: "))

if (idade < 12):
    print("Você é criança.")
elif (idade > 11 and idade < 18):
    print("Você é adolescente.")
else:
    print("Vocé é adulto.")