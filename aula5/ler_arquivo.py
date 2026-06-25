arquivo = open('aula6/arquivo.txt', encoding='utf-8')
#conteudo = arquivo.read()
line = arquivo.readlines()
print(line)
arquivo.seek(0)

for line in arquivo.readlines():
    print(line.strip())