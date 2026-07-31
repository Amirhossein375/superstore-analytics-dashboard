import sqlite3
import pandas as pd

def run_analysis():
    # Connect to the SQLite database
    conn = sqlite3.connect("sales.db")
    
    # SQL query to analyze sales by product category
    query = """
    SELECT 
        c.country AS Country, 
        ROUND(AVG(s.total_amount), 2) AS Avg_Spent
    FROM sales s
    JOIN customers c ON s.customer_id = c.customer_id
    GROUP BY country
    ORDER BY Avg_Spent DESC;
    """
    
    # Load query results into a Pandas DataFrame
    df = pd.read_sql_query(query, conn)
    
    print("\n--- Sales Performance by Product Category ---")
    print(df.to_string(index=False))
    print("---------------------------------------------\n")
    
    conn.close()

if __name__ == "__main__":
    run_analysis()
