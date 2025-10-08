import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


df = pd.read_csv("./data/daily_consumption.csv")

type_count = (df["Category"].value_counts())

plt.bar(type_count.index, type_count.values)

plt.show()