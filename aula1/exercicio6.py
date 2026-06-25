'''Faça um programa que imprima na tela apenas os números ímpares entre 1 e 50.'''



for i in range(50):
    if i % 2 == 1:
        print(i)


# Faça um programa que leia 5 números e informe o maior número.

maior = 0
valores = int(input("Digite a sequencia "))

for i in range(valores):
    num = int(input())
    if num > maior:
        maior = num
print(f"O maior numer é: {maior}")

