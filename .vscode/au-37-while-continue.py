# Sempre que o while ver um break ele interromperá imediatamente o programa a independer da condição.
# Continue volta para o laço ocultando a parte debaixo

contador = 0
while contador <= 100:
    contador += 1

    if contador == 6:
        print('Não vou mostrar o 6.')
        continue

    if contador >= 10 and contador <= 27:
        print('Não vou mostrar o', contador)
        continue

    print(contador)

    if contador == 40:
        break