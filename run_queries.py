import sqlite3
import pandas as pd

conn = sqlite3.connect("equipment.db")

with open("analysis.sql", "r") as file:
    queries = file.read().split(";")

for query in queries:
    if query.strip():
        result = pd.read_sql_query(query, conn)
        print(result)
        print()

conn.close()