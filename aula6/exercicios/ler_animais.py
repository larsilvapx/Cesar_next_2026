with open('aula6/exercicios/animais.txt', 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        linha = linha.strip()
        nome, habitat = linha.split(',')
        if habitat == 'terrestre':
            arquivo.white('')
    
