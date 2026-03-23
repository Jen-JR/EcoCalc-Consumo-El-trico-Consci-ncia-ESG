'''
Docstring for au-21-operadores-logicos-and-or-not
Operadores lógicos
and or not
and: Todas as condições precisam ser verdadeiras
Se qualquer valor for consideradofaçso a espressçao inteura será consideraada falsa
São considerados falsy (visto anteriormente ) => 0 0.0 '' False
Também exisdte o tipo None quie é usado para representar um valor entrada = input ('[E]ntrar [S]air: ')
Avaliação de curto circuito 
'''
entrada = input('[E]ntrar [S]air:')
senha_digitada = input('Senha: ')
senha_permitida = '123456'
if entrada == 'E' and senha_digitada == senha_permitida:
    print('Entrar')
else:
    print('Sair')

    if 1 and 1:
        print (True and 1 and False)
