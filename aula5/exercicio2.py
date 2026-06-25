'''Crie um programa que receba um valor inteiro e avalie se ele é positivo ou negativo.
Essa avaliação deve ocorrer dentro de uma função que retorna um valor booleano.'''

def eh_positivo(num) -> bool:    
    return num >= 0

valor = int(input("Digite um valor: "))
if eh_positivo(valor):
    print("Valor positivo!")
else:
    print("Valor negativo!")
