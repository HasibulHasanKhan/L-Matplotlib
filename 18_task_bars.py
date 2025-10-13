import matplotlib.pyplot as plt
import numpy as np

x = np.array(["A", "B", "C", "D"])
y = np.array([3, 7, 2, 12])

# x = ["APPLES", "BANANAS"]
# y = [400, 350]

# plt.barh(x, y)
# plt.bar(x, y, color='green', width=0.5)
plt.barh(x, y, color='green',  height = 0.5)
plt.show()