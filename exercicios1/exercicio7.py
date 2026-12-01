"""
7) A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia. Cada pãozinho custa R$ 0,50 e a broa custa
R$ 5,00. Ao final do dia, o dono quer saber quanto arrecadou com a venda dos pães e broas (juntos), e quanto deve guardar numa conta de poupança
(10% do total arrecadado). Você foi contratado para fazer os cálculos para o dono. Com base nestes fatos, faça um algoritmo para ler as quantidades de
pães e de broas, e depois calcular os dados solicitados.
"""

paes = int(input("Informe a quantidade de pães franceses vendidos hoje: "))
broas = int(input("Informe a quantidade de broas vendidas hoje: "))

total = (0.5 * paes) + (broas * 5.0)
poupanca = total * 0.1

print(f"O total vendido hoje foi no valor de R${total:.2f} e \nA quantia que deve ser destinada à poupança é R${poupanca:.2f}.")