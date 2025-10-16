import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_excel("data/sales_data.xlsx")

x = data['Quantity']
y = data['Price']

plt.figure(figsize=(8,5))

plt.plot(x, y, marker='o',color='teal', linewidth=2)
plt.title("Monthly Sales Data (Excel)")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.grid(True)
plt.show()

# Display the first few rows
# print(data.head())
