import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


df = pd.read_csv("./data/daily_consumption.csv")

print(df["Category"].value_counts())