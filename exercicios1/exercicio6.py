"""
6) Faça um programa para que leia a idade e o nome de um jogador de futebol.
Categorias:
De 10-17: categorias de base
18-40: profissional
acima de 40: master
abaixo de 10: escolinha
A resposta deverá ser conforme exemplo abaixo:
Entrada:
nome: João
idade: 30
Categoria: Profissional
"""

nome = input("Qual o seu nome? ")
idade = int(input("Qual sua idade? "))

if (idade < 10):
    print("Categoria: escolinha.")
elif (idade > 9 and idade < 18):
    print("Categoria: de base.")
elif (idade > 17 and idade < 41):
    print("Categoria: profissional.")
else:
    print("Categoria: master.")