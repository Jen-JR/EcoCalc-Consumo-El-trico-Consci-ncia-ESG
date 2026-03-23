# While ==> enquanto a condição for verdadeira
# Break ==> Quebrar
# while + condição
# Loop infinito => Quando um código não tem fim
# Programador não gosta de repetir ao longo do código.
condicao = True
# var vazia é sempre True
while condicao:
    #print(1)
    nome = input('Qual o seu nome: ')
    print(f'Seu nome é {nome}')
    if nome == 'sair':
        print('Você saiu do programa.')
        break 
# Estrutura de repetição que mantém até o momento que algo seja atingido

