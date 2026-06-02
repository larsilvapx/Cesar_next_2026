import csv

arquivo_csv = "mini_projetos/dados_financeiros.csv"

meses = []
lucro = []
try:
    with open(arquivo_csv, newline='', encoding='utf-8') as arquivo:
        leitor = csv.reader(arquivo)

        next(leitor)

        for linha in leitor:
            print(linha)
            meses.append(linha[0])
            lucro.append(int(linha[1])) 
except FileNotFoundError:
    print(f"Erro: arquivo {arquivo_csv} não encontrado.")
    
except ValueError as erro:
    print(f"Erro ao converter valores numericos: {erro}")
    
except Exception as erro:
    print(f"Erro inesperado: {erro}")
    

# Total de meses
total_meses = len(meses)

# Total líquido
total = sum(lucro)

# Média dos lucros/perdas
media = total / total_meses

# Mudanças mês a mês
mudancas = []

for i in range(1, len(lucro)):
    diferenca = lucro[i] - lucro[i - 1]
    mudancas.append(diferenca)

# Média das mudanças
media_mudancas = sum(mudancas) / len(mudancas)

# Maior aumento
maior_aumento = max(mudancas)
indice_aumento = mudancas.index(maior_aumento)
data_maior_aumento = meses[indice_aumento + 1]

# Maior redução
maior_reducao = min(mudancas)
indice_reducao = mudancas.index(maior_reducao)
data_maior_reducao = meses[indice_reducao + 1]

# Relatório
relatorio = (
    f"Análise Financeira\n"
    f"----------------------------\n"
    f"Total de meses: {total_meses}\n"
    f"Total: ${total}\n"
    f"Média: ${media:.2f}\n"
    f"Variação da média: ${media_mudancas:.2f}\n"
    f"Maior aumento nos lucros: {data_maior_aumento} (${maior_aumento})\n"
    f"Maior redução nos lucros: {data_maior_reducao} (${maior_reducao})\n"
)

print(relatorio)

with open("relatorio.txt", "w", encoding="utf-8") as arquivo_txt:
    arquivo_txt.write(relatorio)

print("Relatório salvo em relatorio.txt")