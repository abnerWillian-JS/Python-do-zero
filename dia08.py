# contador = 1

# while contador <= 3:
#     print(contador)
#     contador = contador + 1 

# total = 0
# contador = 1

# while contador <= 3:
#     horas = int(input(f'Horas operadas do equipamento {contador}: '))
#     total = total + horas
#     contador = contador + 1

# print(f'Total: {total}h')

# media = total / 3
# print(f'Média: {media:.1f}h')

# horas = int(input('Horas operadas (maior que 0): '))

# while horas <= 0:
#     print('Valor inválido.')
#     horas = int(input('Horas operadas (maior que 0): '))

# print(f'Registrado: {horas}h')

# horas_operadas = int(input('Quantas horas operadas: '))

# while horas_operadas <= 0:
#     print('Valor inválido. Tente novamente!')
#     horas_operadas = int(input('Quantas horas operadas: '))

# falhas = int(input('Quantas falhas teve: '))   

# while falhas <=0:
#     print('Valor inválido. Tente novamente!')
#     falhas = int(input('Quantas falhas teve: '))

# mtbf = horas_operadas / falhas
# print(f'Sua MTBF é: {mtbf:.1f}')

while True:
 horas = int(input('Horas (0 para sair): '))
 if horas == 0:
    break
 print(f'Registrado: {horas}h')

print('Fim')