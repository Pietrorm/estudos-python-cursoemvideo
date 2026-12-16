"""test = []
test.append('Gustavo')
test.append(40)
galera = []
galera.append(test[:])

test[0] = 'Pietro'
test[1] = 18
galera.append(test[:])
print(galera[1])

galera = [['PIETRO', 18], ['MARIA', 20], ['JOAO', 28]]
for p in galera:
    print(f'{p[0]} tem {p[1]} de idade')"""

galera = []
dados = []
totmai = totmen = 0
for c in range(0,2):
    dados.append(str(input('Nome: ')))
    dados.append(int(input('Idade: ')))
    galera.append(dados[:])
    dados.clear()

for p in galera:
    if p[1] >= 18:
        print(f'{p[0]} é maior de idade')
        totmai += 1
    else:
        print(f'{p[0]} é menor de idade')
        totmen += 1

print(f'''Temos {totmai} maior de idade
e {totmen} menor de idade''')