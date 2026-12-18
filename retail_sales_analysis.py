import os

os.makedirs("outputs", exist_ok=True)

import csv

## Step 1: Create an empty list
sales_data=[]

# Step 2: Read CSV file
with open("data/sales_data.csv", "r") as file:
    reader =csv.DictReader(file)
    for row in reader:
        sales_data.append(row)

# Step 3: Display dataset
print("RETAIL SALES DATA")
print("-----------------")        
    
for sale in sales_data:
       print(sale)
       
print("-----------------")
print("Total Records:", len(sales_data))
print("First Record:", sales_data[0])
          
          
# Step 4: Calculate sales for each order

total_revenue = 0

for sale in sales_data:

    quantity = int(sale["Quantity"])
    price = float(sale["Price"])

    sales = quantity * price

    total_revenue += sales

    print(sale["Product"], "Sales: ₹", sales)

print("--------------------------------")
print("Total Revenue: ₹", total_revenue)



# Step 5: Calculate Total Orders and Quantity

total_orders = len(sales_data)

total_quantity = 0

for sale in sales_data:

    quantity = int(sale["Quantity"])

    total_quantity += quantity

print("--------------------------------")
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)


# Step 6: Calculate Average, Highest and Lowest Sales

sales_list = []

for sale in sales_data:

    quantity = int(sale["Quantity"])
    price = float(sale["Price"])

    sales = quantity * price

    sales_list.append(sales)

average_sales = sum(sales_list) / len(sales_list)

highest_sales = max(sales_list)

lowest_sales = min(sales_list)

print("--------------------------------")
print("Average Sales: ₹", average_sales)
print("Highest Sales: ₹", highest_sales)
print("Lowest Sales: ₹", lowest_sales)



# Step 7: Category-wise Sales Analysis

category_sales = {}

for sale in sales_data:

    category = sale["Category"]

    quantity = int(sale["Quantity"])
    price = float(sale["Price"])

    sales = quantity * price

    if category in category_sales:
        category_sales[category] += sales
    else:
        category_sales[category] = sales

print("--------------------------------")
print("CATEGORY-WISE SALES")
print("--------------------------------")

for category, total in category_sales.items():

    print(category, ": ₹", total)

# Step 8: Find High-Value Orders

print("--------------------------------")
print("HIGH VALUE ORDERS")
print("--------------------------------")

for sale in sales_data:

    quantity = int(sale["Quantity"])
    price = float(sale["Price"])

    total_sales = quantity * price

    if total_sales > 20000:

        print(
            "Order ID:", sale["Order_ID"],
            "| Product:", sale["Product"],
            "| Sales: ₹", total_sales
        )



# Step 9: Final Sales Performance Report

print("\n================================")
print("RETAIL SALES PERFORMANCE REPORT")
print("================================")

print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)
print("Total Revenue: ₹", total_revenue)
print("Average Sales: ₹", round(average_sales, 2))
print("Highest Sales: ₹", highest_sales)
print("Lowest Sales: ₹", lowest_sales)

print("\nCATEGORY PERFORMANCE")

for category, total in category_sales.items():
    print(category, ": ₹", total)

print("\nREPORT COMPLETED SUCCESSFULLY")
print("================================")




# Step 10: Export Report to TXT File

with open("outputs/sales_performance_report.txt", "w") as file:

    file.write("RETAIL SALES PERFORMANCE REPORT\n")
    file.write("--------------------------------\n")

    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Total Quantity: {total_quantity}\n")
    file.write(f"Total Revenue: Rs. {total_revenue}\n")
    file.write(f"Average Sales: Rs. {round(average_sales, 2)}\n")
    file.write(f"Highest Sales: Rs. {highest_sales}\n")
    file.write(f"Lowest Sales: Rs. {lowest_sales}\n")

    file.write("\nCATEGORY PERFORMANCE\n")

    for category, total in category_sales.items():
        file.write(f"{category}: Rs. {total}\n")

print("Report saved successfully!")




# Step 11: Export Category Summary to CSV

with open("outputs/category_summary.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Category", "Total Sales"])

    for category, total in category_sales.items():

        writer.writerow([category, total])

print("Category Summary CSV saved successfully!")


# Step 12: Export High Value Orders to CSV

with open("outputs/high_value_orders.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Order_ID",
        "Customer",
        "Product",
        "Category",
        "Total_Sales"
    ])

    for sale in sales_data:

        quantity = int(sale["Quantity"])
        price = float(sale["Price"])

        total_sales = quantity * price

        if total_sales > 20000:

            writer.writerow([
                sale["Order_ID"],
                sale["Customer"],
                sale["Product"],
                sale["Category"],
                total_sales
            ])

print("High Value Orders CSV saved successfully!")



# Step 13: Data Validation

invalid_records = []

for sale in sales_data:

    order_id = sale["Order_ID"]
    quantity = int(sale["Quantity"])
    price = float(sale["Price"])

    if not order_id or quantity <= 0 or price <= 0:

        invalid_records.append(sale)

print("--------------------------------")
print("DATA VALIDATION REPORT")
print("--------------------------------")
print("Total Records:", len(sales_data))
print("Invalid Records:", len(invalid_records))
print("Valid Records:", len(sales_data) - len(invalid_records))
