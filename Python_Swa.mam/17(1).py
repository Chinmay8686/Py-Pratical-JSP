# #assignment question 
# 1. extract total_bill and tip as NumPy arrays.
# 2. Detect missing values in tip and total_bill
# 3. Fill missing tip with te median
# 4. Rank customers by tip percentage.
# 5. scatter plot : total pill vs tip .

    #import required libraries
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load the tip dataset
tips = sns.load_dataset('tips')


#1. Extract total_bill and tip as Numpy arrays.
total_bill_np = tips['total_bill'].to_numpy()

tip_np = tips['tip'].to_numpy()

print("NumPy Array - total_bill;\n", total_bill_np[:10])

print("NumPy Array - tip: \n", tip_np[:10])

# 2. Detect missing values in tip and total_bill. (5 M) 
missing_total_bill = tips['total_bill'].isna().sum() 
missing_tip = tips['tip'].isna().sum()



print("\nMissing total_bill values:", missing_total_bill)
print("Missing tip values:", missing_tip)

# 3. Fill missing tip with the median. (5 M)

median_tip = tips['tip'].median()

tips['tip'] = tips['tip'].fillna (median_tip)

print("\nMedian tip:", median_tip)

print("Missing tip values after filling:", tips['tip'].isna().sum())

# 4. Rank customers by tip percentage. (5 M)

tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100
tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)

print("\nTop 5 ranked customers by tip percentage:")

print(tips[['total_bill', 'tip', 'tip_percent', 'tip_rank']].head())

# 5. scatter plot : total pill vs tip .

plt.figure(figsize=(8, 6))

plt.scatter (tips['total_bill'], tips['tip'])

plt.xlabel('Total Bill ($)')

plt.ylabel('Tip ($)')

plt.title('Scatter Plot: Total Bill vs Tip')

plt.grid(True)

plt.show()