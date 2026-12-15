v_par = []
v_impar = []
valores = []
while True:
    valores.append(int(input('Digite um valor: ')))
    timer = input('Quer continuar [s/n]? ').lower()[0]
    v_par = [vp for vp in valores if vp % 2 == 0]
    v_impar = [vi for vi in valores if vi % 2 == 1]
    if timer == 'n':
        break
print(f'Os valores digitados foram {valores}')
print(f'Os valores pares digitados foram {v_par}')
print(f'Os valores ímpares digitados foram {v_impar}')