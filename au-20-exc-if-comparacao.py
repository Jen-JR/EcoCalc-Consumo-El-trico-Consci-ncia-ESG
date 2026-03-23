'''   Exercicio usando operadores de comparação com o exemplo usar if else e comparação para resolver. Há uma var
que pede um valor pro usuario e outro input pede digitar um valor que ficará salvo e comparará
os dois valores, se inverter os valores será maior ou menor? O que for maior aparecerá primeiro
Não converter para números. Primeiro valor / segundo valor.
Treinar valor é maior se menor exibe segundo.
'''
print('Olá! Vamos comparar números? Digite apenas números para funcionar!')
valor1 = input('Digite um valor: ')
valor2 = input('Digite um segundo valor: ')

print('Vou comparar seus valores e dizer qual é o maior!')

if valor1 > valor2:
    print('O valor 1 é maior! Seu número foi: ', valor1)
else:
    print('O valor 2 é maior! Seu número foi: ', valor2)

print('Você terminou a comparação!')