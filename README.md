
# Retail Sales Performance Analysis

## Project Overview
This project analyzes retail sales data using Python to understand sales performance, product categories, and high-value orders.

## Project Objective
The main objective is to analyze retail sales data and generate useful business insights through Python programming.

## Tools & Technologies
- Python
- CSV
- VS Code

## Dataset
The dataset contains 12 retail sales records with the following columns:
- Order_ID
- Order_Date
- Customer
- Product
- Category
- Quantity
- Price


## Project Features

- Read sales data from CSV file.
- Calculate total revenue.
- Calculate total orders and quantity sold.
- Find average, highest, and lowest sales.
- Analyze category-wise sales.
- Identify high-value orders above ₹20,000.
- Validate sales records.
- Generate a TXT sales performance report.
- Export category summary into CSV.
- Export high-value orders into CSV.

## Project Results

- Total Orders: 12
- Total Quantity Sold: 19
- Total Revenue: ₹218,200
- Average Sales: ₹18,183.33
- Highest Sales: ₹50,000
- Lowest Sales: ₹1,000

## Data Validation

- Total Records: 12
- Valid Records: 12
- Invalid Records: 0

## Project Structure

Retail_Sales_Performance_Analysis/
│
├── data/
│   └── sales_data.csv
│
├── outputs/
│   ├── sales_performance_report.txt
│   ├── category_summary.csv
│   └── high_value_orders.csv
│
├── retail_sales_analysis.py
└── README.md

## How to Run the Project

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

   python retail_sales_analysis.py

## Author
Munsi Sajiya

## Business Insights

1. Electronics generated the highest revenue of ₹194,000.
2. Accessories generated ₹7,200 in revenue.
3. Furniture generated ₹17,000 in revenue.
4. Total revenue from all 12 orders was ₹218,200.
5. Five orders had sales above ₹20,000.
6. All 12 records passed the data validation checks.

## Conclusion

This project demonstrates how Python can be used to analyze retail sales data, calculate business metrics, identify high-value orders, validate records, and generate reports for business decision-making.
