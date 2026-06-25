import numpy as np

# Dados iniciais
nomes = np.array([
    'Ana',
    'Bruno',
    'Carlos',
    'Duda',
    'Eduardo',
    'Fernanda'
])

notas = np.array([
    [8.0, 7.5, 9.0],
    [6.0, 5.5, 7.0],
    [9.0, 8.5, 9.5],
    [4.0, 6.0, 5.0],
    [7.0, 7.0, 7.0],
    [5.0, 4.5, 6.0]
])

# 1. Média por estudante
medias_estudantes = notas.mean(axis=1)
print("Médias dos estudantes:")
for nome, media in zip(nomes, medias_estudantes):
    print(f"{nome}: {media:.2f}")

# 2. Média em cada avaliação
medias_avaliacoes = notas.mean(axis=0)
print("\nMédia por avaliação:")
for i, media in enumerate(medias_avaliacoes, start=1):
    print(f"Avaliação {i}: {media:.2f}")

# 3. Média geral da turma
media_geral = notas.mean()
print(f"\nMédia geral da turma: {media_geral:.2f}")

# 4, 5, 6. Situação dos estudantes
aprovados_mask = medias_estudantes >= 7
recuperacao_mask = (medias_estudantes >= 5) & (medias_estudantes < 7)
reprovados_mask = medias_estudantes < 5

aprovados = nomes[aprovados_mask]
recuperacao = nomes[recuperacao_mask]
reprovados = nomes[reprovados_mask]

print("\nAprovados:", ", ".join(aprovados.tolist()) if aprovados.size > 0 else "nenhum estudante")
print("Recuperação:", ", ".join(recuperacao.tolist()) if recuperacao.size > 0 else "nenhum estudante")
print("Reprovados:", ", ".join(reprovados.tolist()) if reprovados.size > 0 else "nenhum estudante")

# 7. Maior média
indice_maior = medias_estudantes.argmax()
print(f"\nMaior média da turma: {nomes[indice_maior]} ({medias_estudantes[indice_maior]:.2f})")

# 8. Menor média
indice_menor = medias_estudantes.argmin()
print(f"Menor média da turma: {nomes[indice_menor]} ({medias_estudantes[indice_menor]:.2f})")
