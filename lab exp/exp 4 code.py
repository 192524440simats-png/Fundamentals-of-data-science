import numpy as np

sales_data = np.array([10000, 15000, 20000, 25000])

total_sales = np.sum(sales_data)

percentage = ((sales_data[3] - sales_data[0])
              / sales_data[0]) * 100

print("Total Yearly Sales:", total_sales)
print("Percentage Increase:", percentage, "%")
