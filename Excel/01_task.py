import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_excel("data/sales_data.xlsx")

# Display the first few rows
print(data.head())
