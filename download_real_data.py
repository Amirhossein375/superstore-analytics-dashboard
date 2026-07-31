import pandas as pd 


url = "https://raw.githubusercontent.com/LillianPierson/Python-for-Data-Science/master/Superstore-Sales.csv"

df = pd.read_csv(url , encoding= 'latin1')

df.to_csv("superstore.csv" , index= False)

print("real data downloaded and saved")
print(f"len of rows = {len(df)}")

print("--- head of rows ---")
print(df.head())

print("/n sum of null in each colums")
print(df.isnull().sum())
      