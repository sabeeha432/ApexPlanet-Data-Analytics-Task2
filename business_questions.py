import pandas as pd
import sqlite3

# Load dataset
df = pd.read_excel("../dataset/Cleaned_Sales_Dataset.xlsx")

# Create SQLite database
connection = sqlite3.connect("sales_database.db")

# Store dataframe as SQL table
df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

# --------------------------------
# Q1: Sales by Category
# --------------------------------

query1 = """
SELECT
    Category,
    SUM(Total_Sales) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;
"""

print("\nQ1 - Sales by Category")
print(pd.read_sql_query(query1, connection))

# --------------------------------
# Q2: Top 5 Products
# --------------------------------

query2 = """
SELECT
    Product,
    SUM(Total_Sales) AS Total_Sales
FROM sales
GROUP BY Product
ORDER BY Total_Sales DESC
LIMIT 5;
"""

print("\nQ2 - Top 5 Products")
print(pd.read_sql_query(query2, connection))

# --------------------------------
# Q3: Top Cities
# --------------------------------

query3 = """
SELECT
    City,
    SUM(Total_Sales) AS Total_Sales
FROM sales
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT 10;
"""

print("\nQ3 - Top Cities")
print(pd.read_sql_query(query3, connection))

# --------------------------------
# Q4: Monthly Sales
# --------------------------------

query4 = """
SELECT
    Order_Year,
    Order_Month,
    SUM(Total_Sales) AS Total_Sales
FROM sales
GROUP BY Order_Year, Order_Month
ORDER BY Order_Year, Order_Month;
"""

print("\nQ4 - Monthly Sales")
print(pd.read_sql_query(query4, connection))

# --------------------------------
# Q5: Average Order Value
# --------------------------------

query5 = """
SELECT
    AVG(Total_Sales) AS Average_Order_Value
FROM sales;
"""

print("\nQ5 - Average Order Value")
print(pd.read_sql_query(query5, connection))

# --------------------------------
# Q6: Sales by Gender
# --------------------------------

query6 = """
SELECT
    Gender,
    SUM(Total_Sales) AS Total_Sales
FROM sales
GROUP BY Gender
ORDER BY Total_Sales DESC;
"""

print("\nQ6 - Sales by Gender")
print(pd.read_sql_query(query6, connection))

# --------------------------------
# Q7: Most Purchased Products
# --------------------------------

query7 = """
SELECT
    Product,
    SUM(Quantity) AS Total_Quantity
FROM sales
GROUP BY Product
ORDER BY Total_Quantity DESC
LIMIT 10;
"""

print("\nQ7 - Most Purchased Products")
print(pd.read_sql_query(query7, connection))

connection.close()

print("\nSQL ANALYSIS COMPLETED!")