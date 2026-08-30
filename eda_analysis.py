import pandas as pd

# Load cleaned dataset
df = pd.read_excel("../dataset/Cleaned_Sales_Dataset.xlsx")

print("=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# Dataset information
print("\nDATASET SHAPE")
print(df.shape)

print("\nDATA TYPES")
print(df.dtypes)

# --------------------------------
# Numerical Statistics
# --------------------------------

print("\n" + "=" * 60)
print("NUMERICAL SUMMARY STATISTICS")
print("=" * 60)

numerical_columns = [
    "Age",
    "Quantity",
    "Unit_Price",
    "Total_Sales"
]

print(df[numerical_columns].describe())

# --------------------------------
# Categorical Analysis
# --------------------------------

print("\n" + "=" * 60)
print("CATEGORICAL ANALYSIS")
print("=" * 60)

categorical_columns = [
    "Gender",
    "City",
    "Product",
    "Category"
]

for column in categorical_columns:

    print("\n", column)

    print("Unique values:",
          df[column].nunique())

    print(df[column].value_counts().head(10))

# --------------------------------
# Total Sales Analysis
# --------------------------------

print("\n" + "=" * 60)
print("SALES ANALYSIS")
print("=" * 60)

print("Total Sales:",
      df["Total_Sales"].sum())

print("Average Sales:",
      df["Total_Sales"].mean())

print("Maximum Sale:",
      df["Total_Sales"].max())

print("Minimum Sale:",
      df["Total_Sales"].min())

# --------------------------------
# Category Sales
# --------------------------------

category_sales = (
    df.groupby("Category")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSALES BY CATEGORY")
print(category_sales)

# --------------------------------
# Product Sales
# --------------------------------

product_sales = (
    df.groupby("Product")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP PRODUCTS BY SALES")
print(product_sales.head(10))

# --------------------------------
# City Sales
# --------------------------------

city_sales = (
    df.groupby("City")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP CITIES BY SALES")
print(city_sales.head(10))

# --------------------------------
# Gender Sales
# --------------------------------

gender_sales = (
    df.groupby("Gender")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSALES BY GENDER")
print(gender_sales)

# --------------------------------
# Monthly Sales
# --------------------------------

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

monthly_sales = (
    df.groupby(df["Order_Date"].dt.to_period("M"))["Total_Sales"]
    .sum()
)

print("\nMONTHLY SALES")
print(monthly_sales)

# --------------------------------
# Correlation
# --------------------------------

print("\n" + "=" * 60)
print("CORRELATION")
print("=" * 60)

print(
    df[
        ["Age", "Quantity", "Unit_Price", "Total_Sales"]
    ].corr()
)

print("\nEDA COMPLETED SUCCESSFULLY!")
# ==========================================
# MULTIVARIATE ANALYSIS
# ==========================================

import matplotlib.pyplot as plt

# Scatter Plot: Quantity vs Total Sales
plt.figure(figsize=(8, 5))
plt.scatter(df["Quantity"], df["Total_Sales"])
plt.xlabel("Quantity")
plt.ylabel("Total Sales")
plt.title("Quantity vs Total Sales")
plt.show()

# Scatter Plot: Unit Price vs Total Sales
plt.figure(figsize=(8, 5))
plt.scatter(df["Unit_Price"], df["Total_Sales"])
plt.xlabel("Unit Price")
plt.ylabel("Total Sales")
plt.title("Unit Price vs Total Sales")
plt.show()

# Correlation Matrix
correlation = df[
    ["Age", "Quantity", "Unit_Price", "Total_Sales"]
].corr()

print("\n" + "=" * 60)
print("CORRELATION MATRIX")
print("=" * 60)

print(correlation)

# Correlation Heatmap
plt.figure(figsize=(8, 6))

plt.imshow(correlation, cmap="coolwarm")

plt.colorbar()

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=45
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("Correlation Matrix")

plt.show()

print("\nMULTIVARIATE ANALYSIS COMPLETED!")