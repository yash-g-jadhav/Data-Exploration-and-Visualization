import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv("bigmart_sales.csv")

print("Summary Statistics:")
print(df.describe(include='all'))

#Histograms for Item_MRP and Item_Visibility 
plt.subplot(1, 2, 1)
plt.hist(df['Item_MRP'].dropna(), bins=30, edgecolor='black')
plt.title("Histogram of Item_MRP")
plt.xlabel("Item MRP")
plt.ylabel("Frequency")
plt.grid(True, linestyle='--', alpha=0.6)

plt.subplot(1, 2, 2)
plt.hist(df['Item_Visibility'].dropna(), bins=30, color='orange', edgecolor='black')
plt.title("Histogram of Item_Visibility")
plt.xlabel("Item Visibility")
plt.ylabel("Frequency")
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()

# Scatter plot: Item_MRP vs Item_Visibility
plt.figure(figsize=(7, 5))
plt.scatter(df['Item_MRP'], df['Item_Visibility'], alpha=0.6)
plt.title("Scatter Plot: Item_MRP vs Item_Visibility")
plt.xlabel("Item MRP")
plt.ylabel("Item Visibility")
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# Spearman Correlation Heatmap 
numeric_df = df.select_dtypes(include=[np.number])
corr_matrix = numeric_df.corr(method='spearman')

plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Spearman Correlation Heatmap (Numeric Variables)")
plt.tight_layout()
plt.show()

# Find the 10 most related variable pairs 
corr_unstacked = corr_matrix.unstack()
corr_unstacked = corr_unstacked.drop(labels=[(col, col) for col in corr_matrix.columns])  # remove self-correlations
corr_sorted = corr_unstacked.sort_values(ascending=False, key=abs)

top_10_pairs = corr_sorted.head(10)
print("\nTop 10 Most Related Variable Pairs (Spearman):")
print(top_10_pairs)