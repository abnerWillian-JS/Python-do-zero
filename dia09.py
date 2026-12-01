# for i in range(3):
#     print(i)

# for i in range(1, 4):
#     print(i)

# for i in range(0, 10, 2):
#     print(i)

# for letra in ('cb-01'):
#     print(letra)

# total = 0

# for equipamento in range(1, 4):
#     horas = int(input(f'Quantas horas operadas do equipamento {equipamento}: '))
#     total = total + horas

# print(f'Total: {total}h')

# quantos = int(input('Quantos equipamentos? '))
# total = 0

# while quantos <= 0:
#     print('Voce precisa ao menos ter um equipamento')
#     quantos = int(input('Quantos equipamentos? '))

# for equipamento in range(quantos):
#     horas = int(input(f'Quantos horas operou o equipamento {equipamento + 1}? '))
#     total = total + horas

# media = total / quantos

# print(f'Total de horas operadas dos equipamentos: {total} e a média: {media:.1f}h')

horas = int(input('Quantas horas operadas: '))
preventiva = 250

if horas < preventiva:
    print('Sem preventivas ainda')
else:    
    for i in range(preventiva, (horas + 1), preventiva):
        print(f'{i}h')