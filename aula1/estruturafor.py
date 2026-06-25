nome_completo = input("Digite seu nome completo: ")

for nome in nome_completo.split():
    print(nome)

## uso de range
print(list(range(5, 10 )))

pessoa = {
    "nome": "João", "idade": 30, "cidade": "São Paulo"}

for nome, valor in pessoa.items():
    print(f"{nome}: {valor}")