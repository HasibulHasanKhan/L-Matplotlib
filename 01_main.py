import matplotlib.pyplot as plt
import numpy as np

# # Simple plot
# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]

# plt.plot(x, y, color='blue', marker='o', linestyle='--')
# plt.title("My First Matplotlib Plot")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.grid(True)
# plt.show()

x =  np.array([2022, 2023, 2024, 2025])
y = np.array([15, 25, 20, 22])

plt.plot(x, y)
plt.show()