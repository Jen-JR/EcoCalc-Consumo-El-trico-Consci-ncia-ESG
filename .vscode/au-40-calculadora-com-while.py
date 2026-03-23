#. starswith função que compara se começa com há tambem endswith 
var1 = input('Digite um n° ou sair: ')
if var1 != 'sair' and 'S'.lower:
    var2 = input('Digite um n°: ')
    operador = input('Digite a operação: ')
    operador_str = str(operador)
else:
    var2 = 0
    operador_str = ""
    print("Aguarde...")


# Como pedimos var2 e operador antes do loop, eles precisam estar aqui

resultado = ''
sair = 'sair'

try:
    while True:
        # Se digitar sair, o break pula para fora do loop imediatamente
        if var1.lower() == 'sair':
            print("Encerrando a calculadora...")
            break  
        
        print('Sua operação é: ', operador)
        
        # Converte para float para poder calcular
        var1_float = float(var1)
        var2_float = float(var2)
        
        # O primeiro bloco de operação deve ser um IF, os outros ELIF
        if operador_str == '*':
            resultado = var1_float * var2_float

        elif operador_str == '+':
            resultado = var1_float + var2_float

        elif operador_str == '-':
            resultado = var1_float - var2_float

        elif operador_str == '/':
            resultado = var1_float / var2_float

        elif operador_str == '//':
            resultado = var1_float // var2_float
            
        elif operador_str == '%':
            resultado = var1_float % var2_float
            
        else: 
            print('Esse operador não está definido!')
            resultado = "Erro"
        
        print("Resultado:", resultado)
    
        # Pede os novos dados para a próxima rodada
        var1 = input('Digite um n° ou sair: ')
        if var1.lower() != sair:
            var2 = input('Digite um n°: ')
            operador = input('Digite a operação: ')
            operador_str = str(operador)

except ValueError:
    print('Erro: Você digitou caracteres inválidos.')
except ZeroDivisionError:
    print('Erro: Não é possível dividir por zero!')

print('Programa finalizado.')