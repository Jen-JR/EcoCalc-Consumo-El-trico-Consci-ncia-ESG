'''
Docstring for .vscode.au-27-fatiamento-de-strings
Fatiamento de strings
012345678
Olá mundo
-987654321
Fatiamento [i:f:p] inicio | fim | passo [::]
Obs: A função len retorna a qtd de caracteres da str
'''
#strings iteravel == elemento por elemento. Indices posso pegar letra por letra. Indice positivo começa do zero
#indice negativo começa do 1 de traz para frente 

var = 'Olá mundo!'
print(var[5:])
print(var[-4])
#para pegar antes:
print(var[0:5]) #ou [:5]
print(len(var))
#[::-1] inversão de var 
