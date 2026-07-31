import sqlite3

conn = sqlite3.connect('sales.db')
cursor = conn.cursor()


query_to_explain = 'EXPLAIN QUERY PLAN SELECT * FROM superstore_sales WHERE Region = "Nunavut"'

cursor.execute(query_to_explain)

plan = cursor.fetchone()
print("--- Query execution plan before index creation ---")
print(plan)

print("\n --- Building index on the Region column ---")

cursor.execute('CREATE INDEX IF NOT EXISTS idx_region ON superstore_sales(Region);')
conn.commit()
print("sucsseful")

cursor.execute(query_to_explain)
new_plan = cursor.fetchone()

print("--- Query execution plan after index creation ---")
print(new_plan[-1])
conn.close()