# Interpolação, mesma lógica usando format 
# s string
# d e i - int
# f - float
# x e X - Hexadecimal (ABCDEF0123456789)

nome = 'Luiz' #string
preco = 1000.95897643 #float
var = '%s, o preço total foi r$ %f' % (nome, preco)
# Interpolação, uso da porcentagem + o tipo de 'string' entre parenteses só quando há  mais de um valor. O %f'  ' é preenchido pelas variaceis
# É a formatação de string 
# A forma de preenchimento é % tipo % tipo e especificação exemplo .2f para dois numeros % (aqui vem as var que vão substituir as tipo)
# podem ser valores ou o que quer que caiba ao caso. Os locais são chamos de placeholders e recebem criteriosamente o tipo. A quantidade
# de placeholders deve ser a quantidade de dados a preencher
print(var)

#Strings com interpolação 
# Formatação de strings por: fstrings, interpolação, format