import pandas as pd
import sqlite3

# Read the Excel dataset
df = pd.read_excel("equipment_analysis.xlsx", sheet_name="Data")

# Create a SQLite database
conn = sqlite3.connect("equipment.db")

# Store the dataset in a SQL table
df.to_sql("equipment", conn, if_exists="replace", index=False)

# Verify the number of observations
result = pd.read_sql_query(
    "SELECT COUNT(*) AS total_observations FROM equipment",
    conn
)

print(result)

conn.close()