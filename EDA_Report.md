# ApexPlanet Data Analytics Internship – Task 2

# Exploratory Data Analysis (EDA) Report

## 1. Objective

The objective of this analysis is to explore the sales dataset, identify patterns and trends, examine relationships between variables, answer business questions using SQL, and develop a static dashboard of key business metrics.

## 2. Dataset Overview

- Number of records: **1,000**
- Number of columns: **14**
- Total sales: **₹139,399,439.65**
- Average order value: **₹139,399.44**
- Total quantity sold: **5,435**
- Total orders: **992**

## 3. Descriptive Statistics

### Numerical Variables

| Variable | Mean | Median | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Age | 41.35 | 41.00 | 18 | 65 |
| Quantity | 5.43 | 5.00 | 1 | 10 |
| Unit Price | ₹25,486.78 | ₹25,398.74 | ₹145.78 | ₹49,997.53 |
| Total Sales | ₹139,399.44 | ₹108,594.02 | ₹437.34 | ₹493,677.50 |

The average total sales value is higher than the median, indicating that some transactions have relatively high sales values.

## 4. Univariate Analysis

### Gender

- Male records: **511**
- Female records: **489**

Male customers generated **₹72,463,550.63**, while female customers generated **₹66,935,889.02**.

### City

The dataset contains **8 cities**. Patna has the highest sales at **₹20,826,584.43**.

### Product

The dataset contains **6 products**. Laptop is the highest-selling product by revenue at **₹25,443,008.51**.

### Category

The dataset contains **5 categories**. Electronics is the highest-sales category at **₹50,778,581.70**.

## 5. Sales Analysis

### Sales by Category

| Category | Total Sales |
|---|---:|
| Electronics | ₹50,778,581.70 |
| Education | ₹25,031,689.40 |
| Grocery | ₹22,231,711.28 |
| Furniture | ₹21,521,561.48 |
| Fashion | ₹19,835,895.79 |

### Top Products by Sales

| Product | Total Sales |
|---|---:|
| Laptop | ₹25,443,008.51 |
| Mobile | ₹25,335,573.19 |
| Book | ₹25,031,689.40 |
| Rice | ₹22,231,711.28 |
| Chair | ₹21,521,561.48 |
| Shoes | ₹19,835,895.79 |

### Sales by City

| City | Total Sales |
|---|---:|
| Patna | ₹20,826,584.43 |
| Kolkata | ₹18,884,349.57 |
| Bengaluru | ₹18,773,574.32 |
| Mumbai | ₹18,757,050.17 |
| Hyderabad | ₹17,166,766.87 |
| Delhi | ₹16,097,079.00 |
| Pune | ₹14,513,175.90 |
| Gaya | ₹14,380,859.39 |

### Monthly Sales Trend

The highest monthly sales occurred in **2025-03**, with **₹13,059,899.94**.

The lowest monthly sales occurred in **2026-01**, with **₹809,389.99**.

## 6. SQL Business Questions

Seven business questions were answered using SQL:

1. What is the total sales by product category?
2. What are the top 5 products by total sales?
3. Which cities generate the highest sales?
4. What is the monthly sales trend?
5. What is the average order value?
6. Which gender contributes the highest sales?
7. Which products are purchased most frequently?

The SQL queries and their results are stored in the `SQL` folder.

## 7. Multivariate Analysis & Correlation

The following relationships were examined:

- Quantity vs Total Sales
- Unit Price vs Total Sales
- Age vs Total Sales
- Correlation among Age, Quantity, Unit Price and Total Sales

### Correlation Results

| Variable | Age | Quantity | Unit Price | Total Sales |
|---|---:|---:|---:|---:|
| Age | 1.000 | -0.028 | -0.012 | 0.001 |
| Quantity | -0.028 | 1.000 | 0.022 | 0.647 |
| Unit Price | -0.012 | 0.022 | 1.000 | 0.686 |
| Total Sales | 0.001 | 0.647 | 0.686 | 1.000 |

### Interpretation

- **Unit Price and Total Sales** have a positive correlation of approximately **0.686**, indicating a moderately strong positive relationship.
- **Quantity and Total Sales** have a positive correlation of approximately **0.647**, also indicating a moderately strong positive relationship.
- **Age and Total Sales** have an almost zero correlation of approximately **0.001**, indicating little linear relationship.
- Unit Price has a slightly stronger correlation with Total Sales than Quantity.

## 8. Key Business Insights

1. **Electronics is the strongest category**, generating ₹50,778,581.70 in sales.
2. **Laptop is the top product by revenue**, generating ₹25,443,008.51.
3. **Patna is the highest-sales city**, generating ₹20,826,584.43.
4. **March 2025 recorded the highest monthly sales**, at ₹13,059,899.94.
5. **Male customers generated slightly higher sales** than female customers.
6. **Unit Price and Quantity both have positive relationships with Total Sales.**
7. **Age has almost no linear relationship with Total Sales.**

## 9. Business Recommendations

- Focus inventory and promotional activity on the **Electronics category**.
- Maintain strong availability of high-performing products such as **Laptop and Mobile**.
- Investigate successful sales strategies in **Patna** and other high-performing cities.
- Review monthly sales patterns to understand periods of stronger and weaker performance.
- Monitor **Unit Price and Quantity** because both show meaningful positive relationships with sales.
- Avoid using customer age alone as a sales prediction variable because its linear relationship with sales is very weak.

## 10. Static Dashboard

The static dashboard is provided in:

`Dashboard/Task2_Dashboard.xlsx`

The dashboard includes:

- Total Sales
- Average Order Value
- Total Quantity
- Total Orders
- Sales by Category
- Monthly Sales Trend
- Top 5 Products
- Sales by Gender
- Top Cities

## 11. Tools Used

- Python
- Pandas
- Matplotlib
- SQLite
- SQL
- Microsoft Excel

## 12. Conclusion

The EDA and SQL analysis provide an overview of sales performance, product and category contribution, city performance, customer gender contribution, monthly trends, and relationships between numerical variables. The findings are summarized in the static dashboard and can be used to support sales and business decisions.
