print('=======Calculadora Simples=======')
num1 = int(input('Digite o primeiro valor\n'))
num2 = int(input('Digite o primeiro valor\n'))
operacao = int(input("""Digite qual operação você quer realizar:
1 - Adição
2 - Subtração
3 - Multiplicação
4 - Divisão
"""))

def adicao(num1, num2):
    resultado = num1 + num2
    return resultado
def subtracao(num1, num2):
    resultado = num1 - num2 
    return resultado
def multiplicacao(num1, num2):
    resultado = num1 * num2 
    return resultado
def divisao(num1, num2):
    resultado = num1 / num2
    return resultado

if operacao == 1:
    print(f'A adição de {num1} com {num2} é: ', adicao(num1, num2))

elif operacao == 2:
    print(f'A subtração de {num1} com {num2} é: ', subtracao(num1, num2))

elif operacao == 3:
    print(f'A multiplicação de {num1} com {num2} é: ', multiplicacao(num1, num2))

elif operacao == 4:
    print(f'A divisão de {num1} com {num2} é: ', divisao(num1, num2))