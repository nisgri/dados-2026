idade = int(input("Informe sua idade: "))
possui_habilitacao = True

"""
if idade >= 18 and (not possui_habilitacao):
    print("Pode dirigir.")
else:
    print("Não pode dirigir.")
"""

print("Pode dirigir." if idade >= 18 and (not possui_habilitacao) else "Não pode dirigir.")