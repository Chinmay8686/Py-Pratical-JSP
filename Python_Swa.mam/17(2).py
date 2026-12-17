# #2. 
# Case Study 2: Problem Statement Using the car_crashes dataset: 
# 1. Create a NumPy array of total crashes from the dataset. (2 M) 
# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
# 4. Select all rows where speeding rate is greater than median. (5 M) 
# 5. Plot a scatter plot of alcohol vs speeding. (8 M) 

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("car_crashes")
df.head()

#1. Create a NumPy array of total crashes from the dataset
total_crashes_arr = df["total"].to_numpy()

print("Type:", type(total_crashes_arr))
print("Shape:", total_crashes_arr.shape)
print(total_crashes_arr[:10])

# 2. Create a Series for alcohol-related crashes (alcohol).
alcohol_series = df["alcohol"]

print("Type:", type(alcohol_series))
alcohol_series.head()

#  3. Check for missing values and fill missing entries in not_distracted using the column mean.
print("Missing values per column:\n", df.isna().sum())

mean_val = df["not_distracted"].mean()
df["not_distracted"] = df["not_distracted"].fillna(mean_val)

print("\nRemaining missing in 'not_distracted':", df["not_distracted"].isna().sum())