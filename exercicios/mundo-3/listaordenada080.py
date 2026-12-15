dados = []
for c in range(0,5):
    num = int(input('Digite um valor: '))
    if c == 0 or num  > dados[len(dados)-1]:
        dados.append(num)
        print('Adicionando ao final da lista..')
    else:
        pos = 0
        while pos < len(dados):
           if num <= dados[pos]:
               dados.insert(pos,num)
               print(f'Adicionando na posição {pos} da lista..')
               break
           pos += 1
print(f'valores digitados {dados}')