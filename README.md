# 🏬 Global Superstore Analytics & Decision Dashboard

An interactive Business Intelligence (BI) and decision-support web application built to analyze retail transaction data. This application features data cleaning pipelines, query performance optimization via database indexing, advanced SQL analytical modeling, and an interactive pricing simulator.

---

## 📊 Business Case Study & Insights

By analyzing a dataset of **8,399 transaction records** from a retail chain, several critical business insights were uncovered:

1. **The Furniture Profit Crisis (Tables & Bookcases):**
   * While the **Tables** subcategory generated **$1.89 Million** in sales (the highest in the store), it resulted in a net loss of **-$99,062**.
   * By writing unit economics queries, it was discovered that **shipping costs** were the primary driver of this loss, averaging **$57.29 per order**.
   * Air shipping was particularly catastrophic, causing a loss of **-$794.48 per order** for Regular Air.
2. **Product Classification Issues:**
   * Heavy and bulky industrial products like **Hoover Vacuum Cleaners** (-$21k profit) and **Tennsco Metal Lockers** (-$12k profit) were misclassified under the **Office Supplies** category.
   * This allowed them to inherit cheap shipping rates designed for lightweight items (like paper and envelopes), leading to large operational losses.
3. **The Hidden Gem (Labels):**
   * **Labels** generated very low total sales ($38k) but had the highest profit margin in the store at **35.09%**, indicating a prime opportunity for marketing scale.

---

## 🛠️ Technical Features Implemented

* **Data Engineering Pipelines:** Built Python scripts using **Pandas** to clean, impute missing profit margins using grouped-category averages, and ingest raw CSV data into a local **SQLite** database.
* **Query Performance Optimization:** Diagnosed query execution paths using `EXPLAIN QUERY PLAN` and optimized read latency by creating a **B-Tree Index** on the `Region` column.
* **Advanced SQL Modeling:** Utilized **Window Functions (`DENSE_RANK() OVER`)** and **Common Table Expressions (CTEs)** to isolate top and worst performing products per category.
* **Streamlit Caching (`@st.cache_data`):** Implemented application-level caching to prevent redundant database hits, ensuring instant dashboard rendering and smooth slider transitions.
* **What-If Decision Simulator:** Built an interactive pricing slider to simulate the financial impact of a heavy-item shipping surcharge, demonstrating how a $70 surcharge turns the Tables category profitable and increases total company profits by **72% ($214k)**.

---

## ⚙️ Installation & Usage

### 1. Clone the Repository & Setup Environment
```bash
git clone https://github.com/Amirhossein375/superstore-analytics-dashboard.git
cd superstore-analytics-dashboard superstore-analytics-dashboard
```

Create a virtual environment and install the required dependencies:
```bash
python -m venv .venv
# On Windows
.\.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

pip install streamlit pandas
```

### 2. Setup the Database
Run the setup pipeline to download, clean, and load the transaction data into SQLite:
```bash
python download_real_data.py
python clean_data.py
python load_to_sqlite.py
```

### 3. Run the Streamlit Dashboard
```bash
python -m streamlit run superstore_app.py
```

---

## 🗄️ Project Structure
* `superstore_app.py` - The main interactive Streamlit web dashboard.
* `download_real_data.py` - Script to fetch the raw transaction dataset.
* `clean_data.py` - Script for data cleaning and category-based profit margin imputation.
* `load_to_sqlite.py` - ETL script to ingest clean data into the SQLite database.
* `database_tuning.py` - Script used to test and verify database indexing speedups.
* `top_products.py` - Advanced SQL query script to rank product performance.
