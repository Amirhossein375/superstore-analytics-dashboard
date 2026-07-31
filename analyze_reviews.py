import sqlite3
from textblob import TextBlob

# ۱. اتصال به دیتابیس
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# ۲. کوئری برای خواندن شناسه خرید و متن نظرات از جدول reviews
# راهنمایی: باید ستون‌های sale_id و review_text را از جدول مربوطه انتخاب کنی
cursor.execute("SELECT sale_id , review_text FROM reviews")
rows = cursor.fetchall()

print("\n--- Customer Reviews Sentiment Analysis ---")

for sale_id, review_text in rows:
    # محاسبه قطبیت (عددی بین ۱- تا ۱+)
    blob = TextBlob(review_text)
    polarity = blob.sentiment.polarity
    
    # ۳. منطق دسته‌بندی احساسات بر اساس قطبیت (Polarity)
    # اگر بزرگتر از صفر بود -> مثبت (Positive)
    # اگر کوچکتر از صفر بود -> منفی (Negative)
    # در غیر این صورت -> خنثی (Neutral)
    if polarity > 0:
        label = "Positive"
    elif polarity < 0:
        label = "Negative"
    else:
        label = "Neutral"
        
    print(f"Sale ID: {sale_id} | Review: '{review_text}'")
    print(f"Sentiment: {label} (Polarity: {polarity:.2f})\n")


conn.close()