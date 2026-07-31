import sqlite3
import pandas as pd 

conn = sqlite3.connect("sales.db")
query = """
SELECT
 "Product Sub-Category" AS Sub_Category,
 ROUND(AVG(Discount) * 100 , 2 ) AS Avg_Discount_percent,
 ROUND(AVG("Shipping Cost") , 2) AS Avg_Shipping_Cost,
 ROUND(SUM("Shipping Cost") , 2) AS Total_Shippihng_Cost,
 ROUND(AVG(Profit) , 2) AS Avg_Profit
 FROM superstore_sales
GROUP BY "Product Sub-Category"
ORDER BY  Avg_Shipping_Cost DESC;
"""
df = pd.read_sql_query(query , conn)

print(df.to_string(index=False))

conn.close()