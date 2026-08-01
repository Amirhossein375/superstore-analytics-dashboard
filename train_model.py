import sqlite3
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

conn = sqlite3.connect('sales.db')
query ="""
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
df['Month'] = df['Order_Date'].dt.month
df['DayOfWeek'] = df['Order_Date'].dt.day_of_week
df['Sales_lag_1'] =df['Daily_Sales'].shift(1)
df = df.dropna()
df = df.sort_values(by='Order_Date')

train_df = df[df['Year'] < 2012]
test_df = df[df['Year'] == 2012]

features = ['Year' , 'Month' , 'DayOfWeek' , 'Avg_Discount' , 'Sales_lag_1']
x_train = train_df[features]
y_train = train_df['Daily_Sales']

x_test = test_df[features]
y_test = test_df['Daily_Sales']

model = RandomForestRegressor(n_estimators= 100 , random_state= 42)

model.fit(x_train , y_train)
y_pred = model.predict(x_test)

mae = mean_absolute_error(y_test , y_pred)
print(f"Model Mean Absolute Error (MAE): ${mae:,.2f}")

average_sales = y_test.mean()
error_percentage =(mae / average_sales) *100
print(f"Actual average daily sales in 2012: ${average_sales:,.2f}")
print(f"Model relative error percentage:: %{error_percentage:.2f}")