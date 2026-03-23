''' Try / Except
Try => Tentar executar o código
except => Ocorreu algum erro ao tentar executar
Servem para correção de erros
'''

print(1234)
print(456)

# float('a') #python não sabe como converter uma letra como um numero inteiro. ValueError 
numero = input('Vou dobrar o número que você digitar')
#numero.isdigit( ) checa se o usuario digitou apenas numeros
numero_float = float(numero)
print (f'O dobro de {numero} é {numero_float * 2:.2f}')
# Sempre que um usuario enviar algo é necessário tratar o valor.
#FailFast errar e corrigir o erro / captura-lo o mais rapido possível