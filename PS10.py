import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("recipe_data.csv", encoding='ISO-8859-1')
print(df.describe())

df['ABV'].dropna().hist(bins=20, edgecolor='black')
plt.title("Distribution of ABV (Alcohol by Volume)")
plt.xlabel("ABV (%)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

top_styles = df['Style'].value_counts().head(10).index
filtered_df = df[df['Style'].isin(top_styles)]
filtered_df.boxplot(column='IBU', by='Style', grid=False)
plt.title("IBU (Bitterness) by Beer Style")
plt.suptitle("")
plt.xlabel("Beer Style")
plt.ylabel("IBU (Bitterness)")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

df['Style'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Most Common Beer Styles")
plt.xlabel("Beer Style")
plt.ylabel("Count")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()