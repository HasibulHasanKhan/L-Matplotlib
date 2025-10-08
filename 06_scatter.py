import matplotlib.pyplot as plt
import numpy as np


x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

plt.scatter(x, y,
            color='red',
            marker='o',
            s=100,
            alpha=0.7,
            edgecolor='black'
            )



plt.title("Basic Scatter Plot")
plt.title("X Values")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()