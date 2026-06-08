import numpy as np

# 1

num = np.array([10, 20, 30, 40, 50])
print(num)
print(np.min(num))
print(np.mean(num))
print(np.max(num))
print(np.sum(num))

'''
([6.0, 7.5, 8.0, 5.5, 9.0])
```

Crie um novo array adicionando `0.5` ponto a cada nota.

Depois exiba:

* As notas originais;
* As notas corrigidas;
* A média antes da correção;
* A média depois da correção.
'''

notas = np.array([6.0, 7.5, 8.0, 5.5, 9.0])
notas_corrigidas = notas + 0.5

print(f"Notas normais: {notas}")
print(f"Notas corridas: {notas_corrigidas}")
print(f"Media: {notas.mean()}")
print(f"Média corridas: {notas_corrigidas.mean()}")


'''
[Exercício 03] Preços com desconto

Dado o array:

```python
precos = np.array([100, 250, 80, 300, 150])
```

Calcule um novo array com 10% de desconto.

Depois exiba:

* Os preços originais;
* Os preços com desconto;
* O maior preço original;
* O menor preço com desconto.
'''
precos = np.array([100, 250, 80, 300, 150])
descontos = precos - (precos  * 0.1)

print(f"Preços: {precos}")
print(f"Preços com desconto: R${descontos}")
print(f"Maior Valor: {precos.max()}")
print(f"Menor valor com desconto: {descontos.min()}")


'''[Exercício 04] Aprovados e recuperação

Dado o array:

```
python
notas = np.array([4.5, 7.0, 8.5, 5.0, 9.0, 6.5])
```

Crie filtros para exibir:

* Notas maiores ou iguais a 7;
* Notas entre 5 e 6.9;
* Notas menores que 5;
* Quantidade de estudantes aprovados.
'''

notas = np.array([4.5, 7.0, 8.5, 5.0, 9.0, 6.5])
maior_nota = (notas >= 7)
notas_medianas = (notas >= 5) & (notas <= 6.9)
menores_notas = (notas < 5)
qnt_aprovados = np.sum(notas >= 7)

print(f"Notas de aprovação: {notas[maior_nota]}")
print(f"Notas entre 5 a 6.9: {notas[notas_medianas]}")
print(f"Menores notas: {notas[menores_notas]}")
print(f"Quantidade de aprovados: {qnt_aprovados}")
print("------------------------------------------\n")

'''Dado o array:

```python
notas = np.array([
    [8.0, 7.5, 9.0],
    [6.5, 8.0, 7.0],
    [9.5, 8.5, 10.0],
    [5.0, 6.0, 6.5]
])
```

Calcule:

* A média geral;
* A média de cada estudante;
* A média de cada avaliação;
* A maior nota da matriz;
* A menor nota da matriz.
'''

nota_geral = np.array([
    [8.0, 7.5, 9.0],
    [6.5, 8.0, 7.0],
    [9.5, 8.5, 10.0],
    [5.0, 6.0, 6.5]
])

media_geral = np.mean(nota_geral)
media_por_estudante = np.mean(nota_geral, axis=1)

print(f"Média geral: {media_geral}")
print(f"Media por aluno: {media_por_estudante}")



