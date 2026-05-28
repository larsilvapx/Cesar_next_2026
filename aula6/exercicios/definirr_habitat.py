with open('aula6/exercicios/animais.txt','r', encoding='utf-8') as arquivo:

    informe_habitat = input("Informe o habitat do animal: ").strip().lower()

    nome_arquivo = f'aula6/exercicios/animais_{informe_habitat}.txt'

    with open(nome_arquivo, 'w', encoding='utf-8') as novo_arquivo:
        for linha in arquivo:
            linha = linha.strip()
            nome, habitat = linha.split(',')
            if habitat.lower() == informe_habitat:
                novo_arquivo.write(nome +'\n')

print(f"{nome_arquivo} gerado com sucesso!")                
