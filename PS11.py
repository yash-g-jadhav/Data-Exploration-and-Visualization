import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("nba_player_stats.csv")
print(df.columns)

plt.scatter(df['PTS'], df['AST%'], alpha=0.7)
plt.title("Points vs Assists")
plt.xlabel("Points per Game")
plt.ylabel("Assists per Game")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,6))
df['3P%'].dropna().hist(bins=20, edgecolor='black')
plt.title("Distribution of 3-Point Percentage")
plt.xlabel("3-Point Percentage (%)")
plt.ylabel("Frequency")
plt.show()

numeric_df = df.select_dtypes(include=['number'])  # Only numeric columns
corr_matrix = numeric_df.corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap (Numeric Columns)")
plt.tight_layout()
plt.show()