# print('oi'
# print(totall)
# print(720 + '720')
# int('abc')
# print(720 / 0)

# try:
#     horas = int(input('Horas operadas: '))
#     print(f'Registrado: {horas}h')
# except ValueError:
#     print('Digite apenas numeros inteiros')

# while True:
#     try: 
#         horas = (int(input('Horas operadas: ')))
#         break
#     except ValueError:
#         print('Valor inválido. Digite um número inteiro.')

# print(f'Registrado: {horas}h')

# horas = int(input('Quantas horas operadas: '))
# falhas = int(input('Quantas falhas: '))

# horas = int(input('Quantas horas operadas: '))


while True:
    try:
        horas = int(input('Quantas horas operadas: '))
        if horas > 0:
            break
        else:
            print('Digite um numero maior que zero')
    except ValueError:
        print('Valor inválido. Tente denovo')

while True:
    try:
        falhas = int(input('Quantas falhas: '))
        if falhas >= 0:
            break
        else:
            print('Digite um numero maior que zero')
    except ValueError:
        print('Valor inválido. Tente denovo')

try:
    mtbf = horas / falhas
    print(f'Sua mtbf é: {mtbf:.1f}')
except ZeroDivisionError:
    print(f'Não houve falhas no período')
