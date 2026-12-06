valores = []
while True:
    n = int(input('Digite um valor: '))
    if n not in valores:
        valores.append(n)
        print('Valor adicionado com sucesso!')
    else:
        print('Valor duplicado! Não vou adicionar...')
    res = input('Quer continuar[s/n]: ')
    if res in 'Nn':
        break
print(23*'-=')
print(f'Você digitou os valores {valores}')