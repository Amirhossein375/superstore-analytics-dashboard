import sqlite3
import pandas as pd 
import pickle
from sklearn.ensemble import RandomForestRegressor

conn = sqlite3.connect("sales.db")
query = """
SELECT
    "Order Date" AS Order_Date,
    SUM(Sales) AS Daily_Sales,
    AVG(Discount) AS Avg_Discount
FROM superstore_sales
GROUP BY "Order Date";
"""

df = pd.read_sql_query(query , conn)
conn.close()

df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Year'] = df['Order_Date'].dt.year
df["Month"] = df['Order_Date'].dt.month
df['DayOfWeek'] = df['Order_Date'].dt.day_of_week
df = df.sort_values(by='Order_Date')

df['Sales_Lag_1'] = df['Daily_Sales'].shift(1)
df = df.dropna()

train_df = df[df['Year'] <2012]
features = ['Year' , 'Month' , 'DayOfWeek' ,'Avg_Discount', 'Sales_Lag_1']
X_train = train_df[features]
Y_train = train_df['Daily_Sales']

model = RandomForestRegressor(n_estimators=100 , random_state= 42)
model.fit(X_train , Y_train)

with open("sales_model.pkl" , "wb") as file :
    pickle.dump(model ,file)

print("Successful")