#. starswith função que compara se começa com há tambem endswith 

while True:
    print("☕ Olá! Seja bem vind@ ao GeoCafé! Aqui adicionamos cristais deliciosos a sua bebida para metamorfismos de sabor inimagináveis!")
    cliente = input('Para começarmos sua jornada no café geologico, poderia me dizer seu nome, explorador? Insira seu nome:')

    if cliente.replace(" ", "").isalpha() and len(cliente) > 0:
        break  # Sai do loop se estiver correto
   
    else:
    
        print("❌ Erro! Parece que você digitou números ou símbolos. Eu gostaria de saber seu nome geológico!")


print(f"Olá, {cliente}! Sua entrada no café geológico foi validada com sucesso. Vamos agora seguir para o menu!")



# var1 = input('Digite um n° ou sair: ')
# if var1 != 'sair' and 'S'.lower:
#     var2 = input('Digite um n°: ')
#     operador = input('Digite a operação: ')
#     operador_str = str(operador)
# else:
#     var2 = 0
#     operador_str = ""
#     print("Aguarde...")


# # Como pedimos var2 e operador antes do loop, eles precisam estar aqui

# resultado = ''
# sair = 'sair'

# try:
#     while True:
#         # Se digitar sair, o break pula para fora do loop imediatamente
#         if var1.lower() == 'sair':
#             print("Encerrando a calculadora...")
#             break  
        
#         print('Sua operação é: ', operador)
        
#         # Converte para float para poder calcular
#         var1_float = float(var1)
#         var2_float = float(var2)
        
#         # O primeiro bloco de operação deve ser um IF, os outros ELIF
#         if operador_str == '*':
#             resultado = var1_float * var2_float

#         elif operador_str == '+':
#             resultado = var1_float + var2_float

#         elif operador_str == '-':
#             resultado = var1_float - var2_float

#         elif operador_str == '/':
#             resultado = var1_float / var2_float

#         elif operador_str == '//':
#             resultado = var1_float // var2_float
            
#         elif operador_str == '%':
#             resultado = var1_float % var2_float
            
#         else: 
#             print('Esse operador não está definido!')
#             resultado = "Erro"
        
#         print("Resultado:", resultado)
    
#         # Pede os novos dados para a próxima rodada
#         var1 = input('Digite um n° ou sair: ')
#         if var1.lower() != sair:
#             var2 = input('Digite um n°: ')
#             operador = input('Digite a operação: ')
#             operador_str = str(operador)

# except ValueError:
#     print('Erro: Você digitou caracteres inválidos.')
# except ZeroDivisionError:
#     print('Erro: Não é possível dividir por zero!')

# print('Programa finalizado.')