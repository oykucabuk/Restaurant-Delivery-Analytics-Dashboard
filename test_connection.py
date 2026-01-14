import sqlite3
import pandas as pd

# connect to the SQLite file
conn = sqlite3.connect("restaurant.db")

# just ask SQLite what tables exist
query = "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;"
tables = pd.read_sql_query(query, conn)

print(tables)

