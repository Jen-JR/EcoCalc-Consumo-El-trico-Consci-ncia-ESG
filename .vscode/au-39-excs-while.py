'''Acessar cada elemento de uma string e modificar gerando uma nova string'''
##
str_1 = 'Jen Rosa'
tamanho = int(len(str_1))
i = 1

while i in range (1, tamanho + 1): # o mais adequado seria o for pois eu sei quando vai parar. Tenho meu i
    
    # Pega os primeiros 'i' caracteres e adiciona 'i' asteriscos
    #Acumulação
    str_1_fatia = str_1[:i] #str [:i] vai corte a corte adicionando um numero ao contador conforme a iteração
    resultado = '*' + '*'.join(str_1_fatia) + '*' #coloca elemento entre os caracteres, mas nunca no inicio e no final por conta própria
    print(resultado)
    i += 1

    ####

nome = "Jen Rosa"
nome_2 = ''
tamanho = int(len(nome))
i = 0

while i < tamanho:
    letramostrada = nome[i]
    nome_2 += f'*{letramostrada}'
    print(nome_2)
    i += 1