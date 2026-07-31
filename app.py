import streamlit as st
import pandas as pd 
import sqlite3

st.divider()
st.subheader("sales details sort by country")

selected_country = st.selectbox("select a country:" , ["Germany", "Canada", "UAE" , "Iran" , "Turkey"])
conn = sqlite3.connect("sales.db")
filter_query = """
SELECT 
    s.sale_date AS Date, 
    p.product_name AS Product, 
    s.quantity AS Quantity, 
    s.total_amount AS Total_Amount
FROM sales s
JOIN products p ON s.product_id = p.product_id
JOIN customers c ON s.customer_id = c.customer_id
WHERE c.country = ?;
"""

filtered_df = pd.read_sql_query(filter_query , conn , params=(selected_country,))

st.write(f" List of the country's transactions: {selected_country}")
st.dataframe(filtered_df)

st.divider()
st.subheader("💬 Intelligent Analysis of User Feedback (AI)")

reviews_query = """
SELECT 
    s.sale_id AS Sale_ID,
    r.review_text AS Review_Text
FROM reviews r
JOIN sales s ON r.sale_id = s.sale_id
JOIN customers c ON s.customer_id = c.customer_id
WHERE c.country = ?;
"""

df_reviews = pd.read_sql_query(reviews_query , conn , params=(selected_country,))
if not df_reviews.empty :
    from textblob import TextBlob
    sentiments = []
    
    for text in df_reviews['Review_Text']:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        # دسته‌بندی بر اساس قطبیت (Polarity)
        if polarity > 0:
            sentiments.append("Positive 🟢")
        elif polarity < 0:
            sentiments.append("Negative 🔴")
        else:
            sentiments.append("Neutral 🟡")
            
    # اضافه کردن ستون احساسات به جدول پانداز
    df_reviews['AI_Sentiment'] = sentiments
    
    # نمایش جدول نهایی نظرات در وب‌سایت
    st.write(f"نظرات مشتریان در کشور: {selected_country}")
    st.dataframe(df_reviews)
else:
    st.info(f"هیچ نظری برای کشور {selected_country} ثبت نشده است.")


conn.close()