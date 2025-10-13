import matplotlib.pyplot as plt
import numpy as np

x = np.random.normal(2, 1, 7)

plt.hist(x, bins=5, color='skyblue', edgecolor='black')
plt.title('Normal Distribution (mean=2, std=1, size=7)')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()
