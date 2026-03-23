'''
Docstring for .vscode.au-28-excs
Peça para o usuário digitar seu nome, sua idade e
    Se o nome e a idade forem digitados, exiba:
    Seu nome é {nome}
    Seu nome invertido é {nome invertido}
    Se o nome contém (ou não) espaços
    O n° de letras {n} do nome
    A primeira letra do nome {letra}
    a ultima letra do nome {letra}
Se nada for digitado exiba:: 'Desculpe, você deixou campos vazios.'
'''
#in e not in "está entre"

var_nome = input('Olá User! Insira seu nome: ')

if not var_nome:
    print('Desculpe, você deixou campos vazios em nome!')
else: 
    print('Mostrarei agora seu nome invertido! Ele fica: ', var_nome[::-1], 'É o oposto de seu nome normal, que é', var_nome)
    
    if ' ' in var_nome:
        print('Seu nome contém espaços! O tamanho com eles é:', len(var_nome))
    else:
        print('Seu nome não contém espaços! O tamanho sem eles é:', len(var_nome))
        print('A primeira letra do seu nome é: ', var_nome[0:1:])
        print('A ultima letra do seu nome é: ', var_nome[-1::])

var_idade = input('Certo! Agora insira sua idade também: ')

if not var_idade:
    print('Desculpe, você deixou campos vazios em idade!')
else: 
    print('Sua idade é: ', var_idade)



