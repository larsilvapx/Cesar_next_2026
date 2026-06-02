'''Neste desafio, você tem a tarefa de ajudar uma pequena cidade rural a modernizar seu processo de contagem de votos. (Até agora, o tio Cleiton vinha contando-os um por um com confiança, mas, infelizmente, sua concentração não é o que costumava ser.)
- Você receberá um conjunto de dados de enquete chamado [dados_eleicao.csv](https://drive.google.com/file/d/13tarkZMlfvMcHnS8K49pdF-GMYOwgggg/view?usp=sharing). O conjunto de dados é composto por três colunas: `ID do eleitor`, `Município` e `Candidato`. Sua tarefa é criar um script Python que analise os votos e calcule cada uma das seguintes informações:
  - O número total de votos expressos
  - Uma lista completa de candidatos que receberam votos
  - A porcentagem de votos que cada candidato ganhou
  - O número total de votos que cada candidato ganhou
  - O vencedor da eleição com base no voto popular.
- Por exemplo, sua análise deve ser semelhante a esta abaixo:

  ```txt
  Resultados Eleitorais
  -------------------------
  Total de votos: 3521001
  -------------------------
  Khan: 63.0% (2218231)
  Correy: 20.0% (704200)
  Li: 14.0% (492940)
  O'Tooley: 3.0% (105630)
  -------------------------
  Vencedor: Khan
  -------------------------
  ```

- Além disso, seu script final deve imprimir a análise no terminal e exportar um arquivo de texto `resultado.txt` com os resultados.'''

import csv

boca_urna = 'desafios/desafio2/dados_eleicao.csv'

candidatos = []

with open(boca_urna, newline='', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)
    
    next(leitor)
    
    for linha in leitor:
        candidatos.append(linha[2])
        
        
    total_votos = len(candidatos)
    
    
    candidatos_unicos = []
    
    for candidato in candidatos:
        if candidato not in candidatos_unicos:
            candidatos_unicos.append(candidato)
            
    mais_votado = 0
    vencedor = ''
    
    relatorio = (f"Resultados eleitorais\n"
                 f"----------------------------\n"
                 f"Total de votos: {total_votos}\n"
                 f"-----------------------------\n"
        
    )
    
    for candidato in candidatos_unicos:
        votos = candidatos.count(candidato)
        
        percentual = (votos / total_votos) * 100
    
        relatorio += (
            
            f"{candidato}  "
            f"{percentual:.1f}%  "
            f"{votos}\n"
            
        )           
    
        if votos > mais_votado:
            mais_votado = votos
            vencedor = candidato
            
        relatorio += (
            f"---------------------\n"
            f"Vencedor: {vencedor}\n"
            f"-----------------------\n"
        )
    
    print(relatorio)
    
    with open('desafios/desafio2/resultado.txt', 'w', encoding='utf-8') as arquivo:
        arquivo.write(relatorio)    
    
    
    
    
    
        
    