 #if / elif / else
# Marcar o debuger em linha de comentário, ele não para, pois já não ia parar.
#condicao = True
    # else e elif  dependem do if, else sendo o ultimo da execução 

condicao1 = False
condicao2 = False
condicao3 = True
condicao4 = True
    
if condicao1:
    print('Este é o código do para condição 1')
elif condicao2:
    print('Este é o código do para condição 2')
elif condicao3:
    print('Este é o código do para condição 3')
elif condicao4:
    print('Este é o código do para condição 4')
else:
    print('Nenhuma condição foi satisfeita!')

if 10 == 10:
    print('Outro if')

print('Fora do if')