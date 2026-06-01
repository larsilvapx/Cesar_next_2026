import sys

vogais = ['a', 'e', 'i', 'o', 'u']
simbolos = ['@', '&', '!', '*', '#']

for linha in sys.stdin:
    for i in range(len(simbolos)):
        linha = linha.replace(simbolos[i], vogais[i])  
            
            
    print(linha, end='')            
        
    
    