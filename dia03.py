#primeira parte

""" nome = input('Qual o nome do equipamento ')
horas = int(input('Quantas horas operadas? '))

print(nome, (horas + 1))
print(type(horas)) """

#segunda parte

# print(10+2)
# print(10-2)
# print(10/2)
# print(10*2)
# print(10//2)
# print(10**2)
# print(10%2) 

# mtbf = 720 / 7

# print(f'{mtbf}')
# print(f'{mtbf:.1f}')
# print(f'{mtbf:.2f}')

# pergunte o nome do equipamento (texto);
# pergunte as horas operadas (número inteiro);
# pergunte o número de falhas (número inteiro);
# mostre, uma informação por linha, o nome, as horas, as falhas e o MTBF com uma casa decimal, sempre com a unidade h.

equipamento = input('Qual nome do equipamento? ')
horas = int(input('Quantas horas operadas? '))
falhas = int(input('Quantas falhas? '))

mtbf = horas / falhas
preventivas_feitas = horas // 250
falta_desde_ultima = horas % 250
falta_horas = 250 - falta_desde_ultima

print(f'Nome do quipamento: {equipamento}')
print(f'Horas operadas: {horas}')
print(f'Numero de falhas: {falhas}')
print(f'MTBF: {mtbf:.1f}h')
print(f'Preventivas feitas: {preventivas_feitas}, {equipamento}')
print(f'Falta {falta_horas}h para a proxima preventiva')