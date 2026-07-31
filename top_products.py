import sqlite3
import pandas as pd 

conn = sqlite3.connect('sales.db')

query = """
WITH RankedProducts AS (
 SELECT
        "Product Category" AS Category, 
        "Product Name" AS Product_Name,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        DENSE_RANK() OVER (
            PARTITION BY "Product Category" 
            ORDER BY SUM(Profit) ASC
        ) AS Product_Rank
    FROM superstore_sales
    GROUP BY "Product Category", "Product Name"
)
SELECT Category, Product_Rank, Product_Name, Total_Profit
FROM RankedProducts
WHERE Product_Rank <= 3;
"""

df = pd.read_sql_query(query , conn)
print(df.to_string(index=False))

conn.close()
