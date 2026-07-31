import sqlite3
import random
import datetime

def create_database():
    db_path = "sales.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 1. Create Tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        country TEXT,
        signup_date TEXT
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        category TEXT,
        price REAL
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        product_id INTEGER,
        sale_date TEXT,
        quantity INTEGER,
        total_amount REAL,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    )
    """)
    
    # 2. Insert Products
    categories = {
        "Electronics": [("Laptop", 1200), ("Smartphone", 800), ("Headphones", 150), ("Monitor", 300)],
        "Apparel": [("T-Shirt", 25), ("Jeans", 60), ("Jacket", 120), ("Sneakers", 90)],
        "Books": [("Python Guide", 40), ("Startup Playbook", 30), ("Data Science 101", 50), ("Economics", 35)]
    }
    
    product_mapping = []
    for category, items in categories.items():
        for name, price in items:
            cursor.execute("INSERT INTO products (product_name, category, price) VALUES (?, ?, ?)", (name, category, price))
            product_mapping.append((cursor.lastrowid, price))
            
    # 3. Insert Customers (correlated countries and signup dates)
    countries = ["Iran", "Germany", "Canada", "Turkey", "UAE"]
    first_names = ["Amir", "Reza", "Sarah", "Mehdi", "Ali", "Zahra", "John", "Emily", "Ahmet", "Yasemin"]
    last_names = ["Zare", "Hosseini", "Smith", "Yilmaz", "Karimi", "Ahmadi", "Doe", "Muller", "Demir"]
    
    customer_ids = []
    start_date = datetime.date(2025, 1, 1)
    
    for i in range(100):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        country = random.choice(countries)
        signup_date = start_date + datetime.timedelta(days=random.randint(0, 365))
        cursor.execute("INSERT INTO customers (name, country, signup_date) VALUES (?, ?, ?)", (name, country, signup_date.isoformat()))
        customer_ids.append(cursor.lastrowid)
        
    # 4. Insert Sales (with correlated patterns: repeat purchases, quantity, and dates after signup)
    for _ in range(500):
        customer_id = random.choice(customer_ids)
        product_id, price = random.choice(product_mapping)
        
        # Get customer's signup date to ensure sale happens AFTER signup
        cursor.execute("SELECT signup_date FROM customers WHERE customer_id = ?", (customer_id,))
        signup_date_str = cursor.fetchone()[0]
        signup_date = datetime.date.fromisoformat(signup_date_str)
        
        # Sale date is between signup and 60 days after
        sale_date = signup_date + datetime.timedelta(days=random.randint(0, 60))
        quantity = random.choices([1, 2, 3], weights=[80, 15, 5])[0]
        total_amount = price * quantity
        
        cursor.execute("""
        INSERT INTO sales (customer_id, product_id, sale_date, quantity, total_amount)
        VALUES (?, ?, ?, ?, ?)
        """, (customer_id, product_id, sale_date.isoformat(), quantity, total_amount))
        
    conn.commit()
    conn.close()
    print("Database 'sales.db' created successfully with 100 customers and 500 sales!")

if __name__ == "__main__":
    create_database()
