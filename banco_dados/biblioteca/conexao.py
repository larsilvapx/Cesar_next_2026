import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="biblioteca",
    user="postgres",
    password="root"
)
cursor=conn.cursor()
sql="""
select * from livros where ano_publicacao < 1950;
"""
cursor.execute(sql)
# print(cursor.fetchone()) #pega a primeira linha do resultado da consulta
for linha in cursor.fetchall():
    print(linha)
    cursor.close()
    conn.close()