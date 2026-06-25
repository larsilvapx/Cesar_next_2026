import numpy as np


'''
1 - Crie um array NumPy com os seguintes valores:

```python
[10, 20, 30, 40, 50]
```

Depois exiba:

* O array completo;
* O primeiro valor;
* O último valor;
* A quantidade total de elementos;
* O tipo dos dados.
'''

arr = np.array([10, 20, 30, 40, 50])
print("Array completo: ", arr)
print("Primeiro valor: ", arr[0])
print("Último valor: ", arr[-1])
print("Total dos elementos: ", arr.sum())


'''
2 - notas = np.array([6.0, 7.5, 8.0, 5.5, 9.0])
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
print("-" * 30)
print("-" * 30)
print("Notas originais: ", notas)
print("Notas corrigidas: ", notas_corrigidas)
print("Media antes da correção: ", notas.mean())
print("Média após correção: ", notas_corrigidas.mean())

'''
3 - ### [Exercício 03] Preços com desconto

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
print("-" * 30)
precos = np.array([100, 250, 80, 300, 150])
valor_desconto = precos - (precos * 0.1)
print("Preços originais: ", precos)
print("Valores com desconto: ", valor_desconto)
print("Maior valor original: ", precos.max())
print("Menor valor original: ", precos.min())

'''
### [Exercício 04] Aprovados e recuperação

Dado o array:

```python
notas = np.array([4.5, 7.0, 8.5, 5.0, 9.0, 6.5])
```

Crie filtros para exibir:

* Notas maiores ou iguais a 7;
* Notas entre 5 e 6.9;
* Notas menores que 5;
* Quantidade de estudantes aprovados.
'''


notas = np.array([4.5, 7.0, 8.5, 5.0, 9.0, 6.5])
maiores_notas = notas[notas >= 7]
notas_medianas = notas[(notas > 5) & (notas <= 6.9)]
notas_baixas = notas[(notas < 5)]
print("-" * 30)
print("-" * 30)
print("Maiores notas: ", maiores_notas)
print("Notas entre 5 a 6.9: ", notas_medianas)
print("Notas abaixo de 5: ", notas_baixas)

'''
[Exercício 05] Matriz de notas

Dado o array:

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
notas = np.array([
    [8.0, 7.5, 9.0],
    [6.5, 8.0, 7.0],
    [9.5, 8.5, 10.0],
    [5.0, 6.0, 6.5]
])
media_geral = notas.mean()
media_por_estudante = notas.mean(axis=1)
media_avaliacao = notas.mean(axis=0)
maior_nota = notas.max(axis=0)
menor_nota = notas.min(axis=1)
print("-" * 30)
print("-" * 30)
print("Media geral: ", media_geral)
print("Média por estudante: ", media_por_estudante)
print("Média por avaliação: ", media_avaliacao)
print("Maior nota: ", maior_nota)
print("Menor nota: ", menor_nota)

'''
[Exercício 06] Pesos das avaliações

Considere que as três avaliações possuem os seguintes pesos:

```python
pesos = np.array([2, 3, 5])
```

Usando a matriz de notas do exercício anterior, calcule a média ponderada de cada estudante.

Dica:

```python
notas_ponderadas = notas * pesos
```

Depois pense:

* Por que essa multiplicação funciona?
* O que aconteceria se `pesos` tivesse apenas 2 valores?
'''
notas = np.array([
    [8.0, 7.5, 9.0],
    [6.5, 8.0, 7.0],
    [9.5, 8.5, 10.0],
    [5.0, 6.0, 6.5]
])
pesos = np.array([2, 3, 5])

notas_ponderadas = notas * pesos
media_estudantes = np.sum(notas_ponderadas, axis=1) / np.sum(pesos)
print("-" * 30)
print("-" * 30)
print("Média ponderada por estudante: ", media_estudantes)



