import pandas as pd 

df = pd.read_csv("superstore.csv")

missing_rows = df[df['Product Base Margin'].isnull()]

print(f"number of filtered rows {len(missing_rows)}")
print(missing_rows[['Product Name' , 'Product Category' , 'Product Base Margin']].head())