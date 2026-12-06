
import sqlite3
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent

sql = (BASE / "analysis.sql").read_text(encoding="utf-8")

queries = [
    query.strip()
    for query in sql.split(";")
    if query.strip()
]

with sqlite3.connect(BASE / "retail.db") as conn:
    for i, query in enumerate(queries, start=1):

        print(f"\n--- Query {i} ---")

        result = pd.read_sql_query(query, conn)

        print(result.to_string(index=False))
