import math
import random

# A partir do valor do raio informado pelo usuário, calcule a área da circunferência utilizando funções e π (pi) do modulo `math`.

def circuferencia(raio):
    return 2 * math.pi * raio


'''Use o módulo `math` para calcular e exibir:
    - A raiz quadrada de 144;
    - O valor do cosseno de 45° (em radianos);
    - O valor da constante `e` elevado a 2.'''
    
def raiz_quadrada(valor):
    resposta = math.sqrt(valor) 
    return resposta   
    
def cosseno(valor_rad):
    resultado = math.radians(valor_rad)    
    return resultado

def constante(valor_const):
    resultado = math.e ** 2
    return resultado

def simulador_dado(num):
    for i in range(num):
        valores = random.randint(1 , 6)
        if valores == 6:
            print(f"{valores} dano crítico!")
        else:
            print(f"{valores} é o numero sorteado.") 
    return valores           
    
    
        




    
   