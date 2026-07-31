import pandas as pd 

df = pd.read_csv("superstore.csv")

category_means = df.groupby('Product Category' )['Product Base Margin'].mean()

print("---Average profit margin per product category---")
print(category_means)

df['Product Base Margin'] = df.groupby('Product Category')['Product Base Margin'].transform(lambda x : x.fillna (x.mean()))

print("number of null rows")
print(df['Product Base Margin'].isnull().sum())

df.to_csv("superstore_cleaned.csv" , index= False)
print("superstore_cleaned.csv saved!")
