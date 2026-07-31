import sqlite3
import pandas as pd

conn = sqlite3.connect("sales.db")

query = """
SELECT 
 "Order Date" AS Order_Date,
 ROUND(SUM(Sales), 2) AS Daily_Sales
FROM superstore_sales
GROUP BY "Order Date";
"""
df = pd.read_sql_query(query , conn)

conn.close()

df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df = df.sort_values(by='Order_Date')
df['Cumulative_Sales'] = df['Daily_Sales'].cumsum()

print(df.head(15).to_string(index=False))