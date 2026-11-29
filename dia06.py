# horas = 720

# print(horas == 720) #true
# print(horas != 720) #false
# print(horas > 500) #true
# print(horas <= 250) #false
# print(type(horas > 500)) #bool

# horas = int(input('Horas deste a ultima preventiva? '))

# if horas >= 250:
#     print('Preventiva vencida')
# else:
#     print('Dentro do prazo')

# disponibilidade = float(input('Disponibilidade (0 a 1): '))

# if disponibilidade >= 0.95:
#     print('Normal')
# elif disponibilidade >= 0.85:
#     print('Atenção')
# else:
#     print('Crítico')

equipamento = input('Qual o nome do equipamento? ')
horas_operadas = int(input('Quantas horas o equipamento operou? '))
preventiva = 250

falta_preventiva = preventiva - (horas_operadas % preventiva)

if falta_preventiva <= 20:
    print(f'{equipamento} Urgente: preventiva em breve')
elif falta_preventiva <= 50:
    print(f'{equipamento} Programar preventiva')
else:
    print(f'{equipamento} Dentro do prazo')
 

     

     

        