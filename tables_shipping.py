import sqlite3
import pandas as pd 

conn = sqlite3.connect('sales.db')

query = """ 
SELECT
 "Ship Mode" AS Ship_Mode,
 COUNT(*) AS Number_of_Orders,
 ROUND(AVG("Shipping Cost") , 2) AS Avg_Shipping_Cost,
 ROUND(SUM(Sales) , 2) AS Total_Sales,
 ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
WHERE "Product Sub-Category" = 'Tables'
GROUP BY "Ship Mode" 
ORDER BY Total_Profit ASC; 
"""
df = pd.read_sql_query(query , conn)
print(df.to_string(index=False))