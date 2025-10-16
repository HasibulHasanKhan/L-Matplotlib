import pandas as pd
import matplotlib.pyplot as plt

excel = pd.ExcelFile("data/sales_data.xlsx")

for sheet in excel.sheet_names:
    data = pd.read_excel(excel, sheet_name=sheet)
    plt.plot(data['Quantity'], data['Price'], label=sheet)


plt.title("Sales by Year (All Sheets)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.show()