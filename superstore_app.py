import streamlit as st
import sqlite3
import pandas as pd

DB_PATH = "sales.db"

def get_db_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    """Creates and returns a connection to the SQLite database."""
    return sqlite3.connect(db_path)

@st.cache_data
def load_regional_sales(region: str) -> pd.DataFrame:
    """Fetches total sales and profits by category for a specific region."""
    conn = get_db_connection()
    query = """
    SELECT 
        "Product Category" AS Category,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit
    FROM superstore_sales
    WHERE Region = ?
    GROUP BY "Product Category";
    """
    df = pd.read_sql_query(query, conn, params=(region,))
    conn.close()
    return df

@st.cache_data
def load_regional_subcategories(region: str) -> pd.DataFrame:
    """Fetches total profit for all subcategories in a specific region."""
    conn = get_db_connection()
    query = """
    SELECT 
        "Product Sub-Category" AS Sub_Category,
        ROUND(SUM(Profit), 2) AS Total_Profit
    FROM superstore_sales
    WHERE Region = ?
    GROUP BY "Product Sub-Category"
    ORDER BY Total_Profit ASC;
    """
    df = pd.read_sql_query(query, conn, params=(region,))
    conn.close()
    return df

@st.cache_data
def load_simulation_data(region: str) -> pd.DataFrame:
    """Fetches raw transactional sales data for simulation calculations."""
    conn = get_db_connection()
    query = """
    SELECT 
        "Product Sub-Category" AS Sub_Category,
        "Order Quantity" AS Quantity,
        Profit,
        Sales
    FROM superstore_sales
    WHERE Region = ?;
    """
    df = pd.read_sql_query(query, conn, params=(region,))
    conn.close()
    return df

def simulate_shipping_surcharge(df: pd.DataFrame, surcharge: float) -> pd.DataFrame:
    """Applies a shipping surcharge to heavy categories (Tables/Bookcases) and returns updated profit."""
    df_copy = df.copy()
    
    def calculate_row_profit(row):
        if row['Sub_Category'] in ['Tables', 'Bookcases']:
            return row['Profit'] + (row['Quantity'] * surcharge)
        return row['Profit']
        
    df_copy['New_Profit'] = df_copy.apply(calculate_row_profit, axis=1)
    return df_copy
@st.cache_data
def load_cumulative_sales() -> pd.DataFrame:
    """Fetches and calculates cumulative sales over time"""
    conn = get_db_connection()
    query = """
    SELECT 
        "Order Date" AS Order_Date,
        SUM(Sales) AS Daily_Sales
    FROM superstore_sales
    GROUP BY "Order Date" 
    """
    df = pd.read_sql_query(query,conn)
    conn.close()
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    df = df.sort_values(by='Order_Date')
    df['Cumulative_Sales'] = df['Daily_Sales'].cumsum()
    return df

def main():
    st.title("🏬 Global Superstore Executive Dashboard")
    
    # Define available regions
    regions = ['West', 'Ontario', 'Quebec', 'Yukon', 'Atlantic', 'Prarie', 'Nunavut', 'Northwest Territories']
    selected_region = st.selectbox("Select Region for Analysis:", regions)
    
    # Load data using cached functions
    df_sales = load_regional_sales(selected_region)
    df_sub = load_regional_subcategories(selected_region)
    df_sim_raw = load_simulation_data(selected_region)
    
    # Section 1: Sales Performance by Category
    st.subheader(f"📊 Sales Performance in {selected_region}")
    st.dataframe(df_sales, use_container_width=True)
    st.bar_chart(data=df_sales, x="Category", y="Total_Sales")
    
    # Section 2: Subcategory Profit & Loss
    st.divider()
    st.subheader("📉 Detailed Subcategory Profit & Loss")
    st.bar_chart(data=df_sub, x="Sub_Category", y="Total_Profit")
    
    # Section 3: Smart Surcharge Simulator
    st.divider()
    st.subheader("💡 Smart Transport Tariff Simulator")
    st.write("Determine the financial impact of a shipping surcharge on heavy items (Tables & Bookcases):")
    
    surcharge = st.slider("Additional Surcharge per Item ($):", 0, 150, 0)

    # Section 4: Cumulative Sales Growth
    st.divider()
    st.subheader("Cumulative Sales Growth Over Time")
    df_cumulative = load_cumulative_sales()
    st.line_chart(data=df_cumulative , x="Order_Date" , y= "Cumulative_Sales")

    
    if not df_sim_raw.empty:
        df_sim_result = simulate_shipping_surcharge(df_sim_raw, surcharge)
        
        old_profit = df_sim_result['Profit'].sum()
        new_profit = df_sim_result['New_Profit'].sum()
        profit_diff = new_profit - old_profit
        
        # Display simulated metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Original Total Profit", f"${old_profit:,.2f}")
        col2.metric("Simulated Total Profit", f"${new_profit:,.2f}")
        col3.metric("Profit Increase", f"${profit_diff:,.2f}", delta=f"${profit_diff:,.2f}")
        
        # Compare original vs simulated profits visually
        df_grouped = df_sim_result.groupby('Sub_Category')[['Profit', 'New_Profit']].sum().reset_index()
        st.write("📈 Profit vs. Simulated Profit:")
        st.bar_chart(data=df_grouped, x="Sub_Category", y=["Profit", "New_Profit"])



if __name__ == "__main__":
    main()