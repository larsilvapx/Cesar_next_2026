with open('aula6/exercicios/boletim.txt', 'w', encoding='utf-8') as arquivo:
    nome_aluno = input("Informe o nome do aluno:")
    for i in range(1, 5):        
        nota = float(input(f"Infome a {i}ª nota de {nome_aluno}: "))
        arquivo.write(str(nota) +'\n')

notas = []
with open ('aula6/exercicios/boletim.txt', 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        notas.append(float(linha.strip()))

menor = min(notas)
maior = max(notas)
media =sum(notas) / len(notas)

print(f"Nome do aluno: {nome_aluno}")
print(f"Menor nota de: {menor}")
print(f"maior nota de: {maior}")
print(f"Media: {media}")

with open('aula6/exercicios/boletim.txt', 'a', encoding='utf-8') as arquivo:
    arquivo.write("\n ------- Resultado ---------\n")
    arquivo.write(f"Nome do aluno: {nome_aluno}\n")
    arquivo.write(f"\nMenor nota: {menor}\n")
    arquivo.write(f"maior nota: {maior}\n")
    arquivo.write(f"Media: {media}")


    
