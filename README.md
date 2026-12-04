# 🛒 Superstore Sales Analysis | Data Cleaning & Power BI Dashboard

## 📌 Project Overview

This project focuses on analyzing the Superstore retail dataset to extract meaningful business insights through data cleaning, exploratory data analysis (EDA), and interactive Power BI dashboards.

The project uses Python for data preprocessing and cleaning, followed by Power BI for data visualization and business intelligence reporting.

The main objective is to understand sales performance, profitability, customer behavior, product category performance, and regional business trends.

## 🎯 Project Objectives

- Clean and preprocess raw Superstore dataset using Python.
- Identify and handle missing values and duplicate records.
- Perform Exploratory Data Analysis (EDA).
- Analyze sales, profit, quantity, and discount trends.
- Identify top-performing products and categories.
- Evaluate regional and customer segment performance.
- Build an interactive Power BI dashboard.
- Generate actionable business insights.

## 🗂️ Dataset Information

**Dataset:** Sample Superstore Dataset

The dataset contains retail sales transaction records with the following columns:

| Column | Description |
|---|---|
| Row ID | Unique row identifier |
| Order ID | Unique order identifier |
| Order Date | Date of customer order |
| Ship Date | Shipping date |
| Ship Mode | Shipping method |
| Customer ID | Unique customer identifier |
| Customer Name | Customer name |
| Segment | Customer segment |
| Country | Country |
| City | City |
| State | State |
| Postal Code | Postal code |
| Region | Sales region |
| Product ID | Unique product identifier |
| Category | Product category |
| Sub-Category | Product sub-category |
| Product Name | Product name |
| Sales | Sales amount |
| Quantity | Quantity sold |
| Discount | Discount percentage |
| Profit | Profit earned |

## 🛠️ Tools & Technologies

- **Python:** Data cleaning and analysis
- **Pandas:** Data manipulation
- **NumPy:** Numerical operations
- **Matplotlib:** Data visualization
- **Seaborn:** Statistical visualization
- **Power BI:** Interactive dashboards and reporting
- **DAX:** Measures and calculated metrics
- **Jupyter Notebook / VS Code:** Development environment
- **Excel / CSV:** Dataset storage

## 🧹 Data Cleaning & Preprocessing

The following data cleaning steps are performed:

1. Loaded the raw dataset using Pandas.
2. Inspected dataset structure using `head()`, `info()`, and `describe()`.
3. Checked missing values.
4. Identified duplicate records.
5. Converted Order Date and Ship Date into datetime format.
6. Checked data types and corrected inconsistencies.
7. Validated numerical columns such as Sales, Quantity, Discount, and Profit.
8. Prepared the cleaned dataset for Power BI.

## 📊 Exploratory Data Analysis (EDA)

The analysis focuses on:

- Total Sales and Total Profit
- Sales by Category and Sub-Category
- Regional Sales Performance
- Customer Segment Analysis
- Monthly and Yearly Sales Trends
- Top 10 Products by Sales
- Top 10 Customers by Sales
- Discount vs Profit Analysis
- Shipping Mode Analysis

## 📈 Power BI Dashboard

The Power BI dashboard is designed to provide an interactive view of business performance.

### Dashboard Pages

**1. Sales Overview**
- Total Sales
- Total Profit
- Total Orders
- Total Quantity
- Monthly Sales Trend
- Sales by Region

**2. Product Analysis**
- Sales by Category
- Profit by Sub-Category
- Top 10 Products
- Product Performance

**3. Customer Analysis**
- Sales by Customer Segment
- Top 10 Customers
- Customer Contribution

**4. Regional Analysis**
- Sales by State
- Sales by Region
- Geographic Sales Distribution

**5. Shipping & Profit Analysis**
- Sales by Ship Mode
- Average Discount
- Profitability Analysis
- Discount vs Profit

## 📐 Key DAX Measures

```dax
Total Sales =
SUM(Orders[Sales])

Total Profit =
SUM(Orders[Profit])

Total Quantity =
SUM(Orders[Quantity])

Total Orders =
DISTINCTCOUNT(Orders[Order ID])

Total Customers =
DISTINCTCOUNT(Orders[Customer ID])

Profit Margin =
DIVIDE(
    [Total Profit],
    [Total Sales],
    0
)

Average Order Value =
DIVIDE(
    [Total Sales],
    [Total Orders],
    0
)
```

## 💡 Business Questions

This project aims to answer the following business questions:

1. What is the total sales and profit generated?
2. Which product category generates the highest revenue?
3. Which region contributes the most to sales?
4. Which products generate the highest profit?
5. Which customer segment generates the most revenue?
6. What are the monthly and yearly sales trends?
7. Does a higher discount affect profitability?
8. Which shipping mode is most frequently used?
9. Which states have the highest sales?
10. Which customers contribute the most to overall revenue?

## 📁 Project Structure

```text
Superstore-Sales-Analysis/
│
├── Dataset/
│   ├── Sample - Superstore.csv
│   └── Superstore_Cleaned.csv
│
├── Python/
│   └── data_cleaning_eda.ipynb
│
├── PowerBI/
│   └── Superstore_Dashboard.pbix
│
├── Screenshots/
│   ├── sales_overview.png
│   ├── product_analysis.png
│   ├── customer_analysis.png
│   └── regional_analysis.png
│
└── README.md
```

## 🚀 Project Workflow

```text
Raw Dataset
     ↓
Data Inspection
     ↓
Data Cleaning (Python)
     ↓
Exploratory Data Analysis
     ↓
Cleaned Dataset
     ↓
Power BI Data Modeling
     ↓
DAX Measures
     ↓
Interactive Dashboard
     ↓
Business Insights
```

## 📌 Key Learnings

- Practical experience with data cleaning using Pandas.
- Handling missing values and duplicate records.
- Working with dates and numerical data.
- Performing exploratory data analysis.
- Creating DAX measures in Power BI.
- Building interactive business dashboards.
- Translating raw data into meaningful business insights.

## 👨‍💻 Author

**Sheheryar Ahmed**
**quebenix Technology**

Data Analyst | Power BI | SQL | Python | Excel

- GitHub: https://github.com/sheheryarhilal1
- Portfolio: https://incredible-banoffee-7728a3.netlify.app/

---

⭐ If you find this project useful, feel free to star the repository!
