import pandas as pd

'''
1 Crie um DataFrame com os seguintes dados:

nome      idade   cidade     nota
Ana       18      Recife     8.5
Bruno     21      Olinda     6.0
Carlos    19      Recife     9.0
Duda      20      Jaboatão   5.5
Depois exiba:

A tabela completa;
As duas primeiras linhas;
O formato da tabela com shape;
Os tipos das colunas com dtypes.
'''
dados = {
    "nome": ["Ana", "Bruno", "Carlos", "Duda"],
    "idade": [18, 21, 19, 20],
    "cidade": ["Recife", "Olinda", "Recife", "Jaboatão"],
    "nota": [8.5, 6.0, 9.0, 5.5]
}

df = pd.DataFrame(dados)

# Tabela completa:
print("Tabela Completa:")
print(df)

# Duas primeira linhas:
print("\nDuas primeira linhas:")
print(df.head(2))

# Formato da tabela:
print("\nShape:")
print(df.shape)

#Tipo de coluna:
print("\nDtypes:")
print(df.dtypes)

'''
2- Usando o `DataFrame` do exercício anterior, exiba:

* Apenas a coluna `nome`;
* As colunas `nome` e `nota`;
* A primeira linha usando `iloc`;
* O nome da terceira pessoa usando `loc` ou `iloc`.
'''

print("\n exibindo a coluna")
print(df["nome"])

print("\n colunas nome e notas")
print(df[["nome","nota"]])

print("\nprimeia linha iloc")
print(df.iloc[0])

print("\nnome da terceira pessoa iloc")
print(df.iloc[2]["nome"])
