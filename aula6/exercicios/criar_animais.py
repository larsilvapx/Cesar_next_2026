with open('aula6/exercicios/animais.txt','r') as arquivo:

    with open('aula6/exercicios/animais_terrestres.txt','w') as novo_arquivo:    
        for linha in arquivo:
            habitat = input("Informe o habitat do animal: ")
            linha = linha.strip()
            nome, habitat = linha.split(',')
            if habitat == 'terrestre':
                novo_arquivo.write((nome)+'\n')
