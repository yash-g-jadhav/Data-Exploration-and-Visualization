import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("weather_aus.csv")

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

city = "Sydney"

city_df = df[df['Location'] == city].sort_values('Date')

# Plot
plt.plot(city_df['Date'], city_df['MaxTemp'], linewidth=2)
plt.title(f"Maximum Temperature Over Time - {city}")
plt.xlabel("Date")
plt.ylabel("Max Temperature (°C)")
plt.grid(True)
plt.tight_layout()
plt.show()

plt.hist(df['Rainfall'].dropna(), bins=30, edgecolor='black')
plt.title("Rainfall Distribution Across Australia")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Frequency")
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()


corr_features = df[['Temp9am', 'Temp3pm', 'Humidity9am', 'Humidity3pm', 'Pressure9am', 'Pressure3pm']]

# Compute correlation matrix
corr_matrix = corr_features.corr()

# Plot heatmap
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap: Temperature, Humidity, and Pressure")
plt.tight_layout()
plt.show()
