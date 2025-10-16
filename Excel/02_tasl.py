import pandas as pd
import matplotlib.pyplot as plt

# data = pd.read_excel("data/sales_data.xlsx", sheet_name="2025_Sales")

## Read Specific Columns Only :
# data = pd.read_excel("sales_data.xlsx", usecols=["Month","Sales"]) 

xls = pd.ExcelFile("data/sales_data.xlsx")
print(xls.sheet_names)
