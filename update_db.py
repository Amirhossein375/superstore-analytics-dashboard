import sqlite3
#connect to db 
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews(
    review_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_id INTEGER,
    review_text TEXT,
    FOREIGN KEY (sale_id) REFERENCES sales(sale_id)
)

""")
# نظرات را به همراه شماره خریدی که به آن مربوط می‌شوند تعریف می‌کنیم
# مثلاً نظر اول برای خرید شماره ۱۰، و نظر دوم برای خرید شماره ۲۰
reviews_data = [
    (10, "Hi i bought this product i very happy and satisfy for this perches"),
    (20, "this product is high quality")
]
for sale_id, text in reviews_data:
    # ارسال دو پارامتر به صورت تاپل دو عضوی
    cursor.execute(
        "INSERT INTO reviews (sale_id, review_text) VALUES (?, ?)", 
        (sale_id, text)
    )

conn.commit()
conn.close()