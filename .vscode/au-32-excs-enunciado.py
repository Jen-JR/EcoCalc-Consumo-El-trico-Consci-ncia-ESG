#   [Exercício 01]

# Faça um programa que peça ao usuário para digitar um numero inteiro
# informe se é par ou impar; caso o user não digite um numero inteiro 
# informe que não é um numero inteiro


user_number = input('Digite um número: ')
# [coloque aqui a variavel].isdigit() transforma em numero
# f'' para quando vir a usar uma variavel dentro f' {entre colchetes vem sua var} '
user_number_float = int(user_number)
user_number_float_check = user_number_float % 2 #se é divisivewl e sobra resto
# Check:
if user_number_float_check == 0:
    print(f"O numero {user_number_float} é par.")
else:
    print(f'O numero {user_number_float} é ímpar')

# Outra resolução
# # entrada = input('Digite a hora')
# try:
#     hora int(entrada)
#  if hora >=0 <=-11:
# elif  >= 18 and hora <=23:
# else 
# except (')



# [Exercício 02]

#Faça um programa que pergunte a hora ao user e, baseando-se no horário descrito, exiba a saudação apropriada
#Sempre que se quer trabalhar com numero, você quer transformar aquilo com numero
#Necessário converter

'''
entrada = input('Olá user! Que horas são? Escreva um número de 00 a 24')
try:
except:



'''




print('Olá user! Que horas são? Escreva um número de 00 a 24')
horas = input('Horas:')
horas_n = int(horas)

if horas_n >= 18:
    print('Muito boa noite!')
elif horas_n < 18 and horas_n >= 12:
    print('Uma boa tarde!')
else:
    print('Bom dia!')

#   [Exercício 03]

#Um programa que peça o primeiro nome do user. Se o nome tiver 4 letras ou menos => "Seu nome é curto"; entre 5-6 => "Nome com comprimento normal"
# se maior, "Seu nome é mais longo que a média."
# Sempre que precisa trabalhar com um tipo, converta para ele 

nome = input('Olá User! Qual seu nome? ')
nome_user = str(nome)
comprimento_nome = len(nome_user)

if comprimento_nome <= 4:
    print('Seu nome é curto')
elif comprimento_nome <= 6 and comprimento_nome >= 5:
    print('Nome tem comprimento normal')
else:
    print('Seu nome é mais longo que a média.')