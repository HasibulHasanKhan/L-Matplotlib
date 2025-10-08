import matplotlib.pyplot as plt
import numpy as np

# Bar chart = compare categories of data by representing each category with a b

categories = np.array(["Grains", "Fruit", "Vegetables", "Protein", "Dairy"])
values = np.array([4, 3, 2, 5, 3])

plt.bar(categories, values, color="skyblue")
# plt.barh(categories, values, color="skyblue")

plt.title("Daily Consumption.")
plt.xlabel("Food")
plt.ylabel("Quantity")

plt.show()