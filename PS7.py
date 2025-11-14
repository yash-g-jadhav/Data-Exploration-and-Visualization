import numpy as np
import pandas as pd

df = pd.read_csv("weather_aus.csv")

print("Summary statistics for numerical columns:\n")
print(df.describe())

Q1 = df['Rainfall'].quantile(0.25)
Q3 = df['Rainfall'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f"\nRainfall IQR: {IQR:.2f}")
print(f"Lower bound: {lower_bound:.2f}")
print(f"Upper bound: {upper_bound:.2f}")

outliers=df[(df['Rainfall']<lower_bound)|(df['Rainfall']>upper_bound)]
print(f"Number of outliers is: {len(outliers)}")

df_removed = df[(df['Rainfall'] >= lower_bound) & (df['Rainfall'] <= upper_bound)]
print(f"Rows before removal: {len(df)}")
print(f"Rows after removal: {len(df_removed)}")
print(f"Rows removed: {len(df) - len(df_removed)}")

df_capped = df.copy()
df_capped['Rainfall'] = np.where(
    df_capped['Rainfall'] > upper_bound, upper_bound,      # Cap high outliers
    np.where(df_capped['Rainfall'] < lower_bound, lower_bound, df_capped['Rainfall'])  # Cap low outliers
)

df_removed.to_csv("weather_aus_cleaned_removed.csv", index=False)
df_capped.to_csv("weather_aus_cleaned_capped.csv", index=False)