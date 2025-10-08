import matplotlib.pyplot as plt
import numpy as np

categories = ["Hasib", "Hasan", "Emon", "Yeasin"]
values = np.array([300, 220, 275, 200])
colors = ["red", "yellow", "blue", "green"]

plt.pie(values, 
          labels=categories,
          autopct="%1.1f%%",
          colors=colors,
          explode=[0, 0, 0, 0.1],
          shadow=True
        )

plt.title("Name...")

plt.show()