import matplotlib.pyplot as plt
import numpy as np

x = np.array([2021, 2022, 2023, 2024])
y1 = np.array([12, 15, 20, 25])
y2 = np.array([10, 12, 7, 25])


line_style = dict(  marker=".",
                    markersize=30,
                    markerfacecolor="#1323dc",
                    markeredgecolor="#16c4eb",
                    linestyle="solid",
                    linewidth=4)

plt.plot(x, y1, **line_style)
plt.plot(x, y2, **line_style)

plt.show()