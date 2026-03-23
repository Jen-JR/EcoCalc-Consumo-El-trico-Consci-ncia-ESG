a = 'A'
b = 'B'
c = 1.1
formato = ''.format(a,b,c)
print(formato)
string = 'a={} b={}'
# Erro "out of range" => está fora do intervalo, erro que está buscando já acabou
# Pode dar índice para as chaves, parametro é o valor que dá nome e está dentro dos colchetes
# Uma vez dado os parâmetros deve-se chama-los e igualar a variavel que recebeu o índice. Tudo dps de
# um parâmetro nomeado precisa ser nomeado
formato = string.format( nome1=a, nome2=b, nome3=c)