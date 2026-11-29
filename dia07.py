# horas = 720
# falhas = 4

# print(horas > 500 and falhas > 5) #false
# print(horas > 500 or falhas > 5) #true
# print(not horas > 500) #false
# print(horas > 500 and not falhas > 5) #true

# horas_operadas = int(input('Quantas horas operadas: '))
# falhas = int(input('Quantas falhas: '))

# if horas_operadas > 500 and falhas >= 4:
#     print('Equipamento problemçatico')
# else:
#     print('Situação normal')

# disponibilidade = float(input('Disponibilidade (0 a 1): '))

# if disponibilidade >= 0.95:
#     print('Normal')
# if disponibilidade >= 0.85 and disponibilidade < 0.95:
#     print('Atenção')
# if disponibilidade < 0.85:
#     print('Crítico')

# tipo = input('Tipo (preventiva ou corretiva): ')

# if tipo == 'preventiva' or tipo == 'corretiva':
#     print('Tipo válido')
# else:
#     print('Tipo inválido')

equipamento = input('Qual o nome do equipamento? ')
disponibilidade = float(input('Qual a DF do equipamento? '))
falhas = int(input('Quantas falhas teve o equipamento? '))
operando = input('Equipamento em operação (s/n)? ')

if disponibilidade < 0.85 or falhas >= 5:
    print(f'{equipamento}: Crítico')
elif disponibilidade < 0.95 or falhas >= 3:
  print(f'{equipamento}: Atenção')
else:
  print(f'{equipamento}: Normal')

if operando == 's':
  if falhas >= 3:
    print('Operando com risco')
  else:
    print('Operando normal')
else:
  print('Parado')


  
  