pessoas = []
dados = []
maiorp = menorp = 0
while True:
    dados.append(str(input('Nome: ')))
    dados.append(float(input('Peso: ')))
    if len(pessoas) == 0:
        maiorp = menorp = dados[1]
    else:
        if dados[1] > maiorp:
            maiorp = dados[1]
        if dados[1] < menorp:
            menorp = dados[1]
    pessoas.append(dados[:])
    dados.clear()
    timer = input('Quer continuar[s/n]? ').strip().lower()[:1]
    if timer == 'n':
        break

print(f'Ao todo foram {len(pessoas)} pessoas cadastradas!')
print(f'O maior peso foi de {maiorp:.1f}KG. Peso de ', end='')
for p in pessoas:
    if p[1] == maiorp:
        print(f'{p[0]}', end='')
print()
print(f'O menor peso foi {menorp:.1f}KG. Peso de ', end='')
for p in pessoas:
    if p[1] == menorp:
        print(f'{p[0]}', end='')
print()