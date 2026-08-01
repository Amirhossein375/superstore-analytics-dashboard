import sqlite3
import pandas as pd

conn = sqlite3.connect('sales.db')
query = """
SELECT 
 "Order Date" AS Order_Date,
  SUM(Sales) As Daily_Sales
FROM superstore_sales
GROUP BY "Order Date";
"""

df = pd.read_sql_query(query , conn)
conn.close()

df['Order_Date'] = pd.to_datetime(df['Order_Date'])

df['Year'] = df['Order_Date'].dt.year
df['Month'] = df['Order_Date'].dt.month
df['DayOfWeek'] = df['Order_Date'].dt.day_of_week

df = df.sort_values(by='Order_Date')

print(df.head())