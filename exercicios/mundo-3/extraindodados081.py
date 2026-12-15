dados = []
while True:
    valores = int(input('Digite um valor: '))
    dados.append(valores)
    timer = input('Quer continuar [s/n]? ').lower()[0]
    if timer == 'n':
        break
    
dados.sort(reverse=True)
print(f'Você digitou {len(dados)} elementos...')
print(f'Os valores em ordem decrescente são {dados}')
if 5 in dados:
    print('O valor 5 faz parte da lista!')
else:
    print('O valor 5 não faz parte da lista..')