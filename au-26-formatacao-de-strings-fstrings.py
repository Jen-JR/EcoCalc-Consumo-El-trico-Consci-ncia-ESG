# s - string
# d - int
# f - float
# <n° de digitos>f
# x ou X Hexadecimal
# (Caractere) (><^)(quantidade)
# > - esquerda
# < direita
# ^ centro 
# Sinal - ou +
# Ex.: 0>-100, .1f
#Conversion flags - !r [_repr_] !s [_str_] !a [_ask_] 
# Desejo fazer uma formatação qualquer.
var = 'ABC' #pad é dar um n° fixo de caracteres em uma variavel 
print(f'{var:->10}') # : >10 | Preenche 10 caracteres a esquerda
print(f'{var:-<10}') # Formata a var de interesse dentro da 'f' 
# .2f ou no local do 2 qualquer outro número para o numero de casas decimais desejadas
# f para formatação de maneira geral. +,.1f aparece positivo quando o n° for positivo a ',' formnata
# a forma do numero com separador como ',' e .n° o numero de numeros a aparecer depois    
print(f'O hexadecimal de 1500 é {1500:08x}')

# 'f'strings funciona em analogo a função format
