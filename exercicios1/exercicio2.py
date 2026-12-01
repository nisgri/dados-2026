"""2) Criar um algoritmo que receba quatro notas e calcule a média. Se a média for maior que 7 deverá ser exibida a mensagem aprovado
caso contrário deverá ser exibida a mensagem reprovado."""

nota1 = float(input("Informe o valor da primeira nota: "))
nota2 = float(input("Informe o valor da segunda nota: "))
nota3 = float(input("Informe o valor da terceira nota: "))
nota4 = float(input("Informe o valor da quarta nota: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

if (media > 6.9):
    print("Aluno(a) aprovado(a).")
else:
    print("Aluno(a) reprovado(a).")