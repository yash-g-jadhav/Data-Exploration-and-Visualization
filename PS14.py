import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv("recipe_data.csv", encoding='ISO-8859-1')

print("Summary Statistics:")
print(df.describe(include='all'))

# Focus on main numeric features: ABV, IBU, Color
key_features = ['ABV', 'IBU', 'Color']
print("\nKey Feature Statistics:")
print(df[key_features].describe())

plt.figure(figsize=(12, 4))
for i, col in enumerate(key_features):
    plt.subplot(1, 3, i+1)
    plt.hist(df[col].dropna(), bins=25, edgecolor='black')
    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

sns.pairplot(df[key_features].dropna(), diag_kind='kde')
plt.suptitle("Pairplot of ABV, IBU, and Color", y=1.02)
plt.show()

# --- 5. Correlation heatmap ---
numeric_df = df.select_dtypes(include=[np.number])
corr_matrix = numeric_df.corr(method='pearson')

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap (Numeric Features)")
plt.tight_layout()
plt.show()

# Identify redundant features
# Find highly correlated pairs (|r| > 0.85)
corr_pairs = corr_matrix.unstack().sort_values(ascending=False, key=abs)
corr_pairs = corr_pairs.drop(labels=[(c, c) for c in corr_matrix.columns])  # remove self-correlations
high_corr = corr_pairs[corr_pairs.abs() > 0.85]

print("\nHighly Correlated (Redundant) Feature Pairs:")
print(high_corr)

# Keep only non-redundant features
redundant = set()
for (f1, f2), val in high_corr.items():
    redundant.add(f2)  # arbitrarily drop second in pair

useful_features = [f for f in numeric_df.columns if f not in redundant]

print(f"\nUseful (Non-redundant) Features: {useful_features}")