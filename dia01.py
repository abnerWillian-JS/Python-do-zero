equipamento = 'cb-01'
horasOperadas = 720
falhas = 3

mtbf = horasOperadas // falhas

print(f'o equipamento {equipamento}, trabalhou {horasOperadas} e teve {falhas} falhas')
print(f'MTBF do equipamento {equipamento} é {mtbf}')
