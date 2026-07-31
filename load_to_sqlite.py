import sqlite3
import pandas as pd 

df = pd.read_csv("superstore_cleaned.csv")

conn = sqlite3.connect("sales.db")

df.to_sql('superstore_sales', conn , if_exists='replace' , index=False)

print("The cleaned data was successfully transferred to the superstore_sales table!")

cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM superstore_sales")
count = cursor.fetchone()[0]
print(f"number of rows transferred to db : {count}")

conn.close