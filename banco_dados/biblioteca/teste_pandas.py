import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:root@localhost:5432/biblioteca"
)

sql = """
SELECT *
FROM livros;
"""

df = pd.read_sql(sql, engine)

print(df)