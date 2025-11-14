import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("adult_income.csv")
print(df.describe())

df['age'].hist(bins=20, edgecolor='black')
plt.title("Distribution of Age")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.grid(False)
plt.tight_layout()
# plt.savefig("hist_age.png")
# plt.close()
plt.show()

df.boxplot(column='hours.per.week', by='income', grid=False)
plt.title("Hours per Week by Income Group")
plt.suptitle("")  # removes automatic matplotlib title
plt.xlabel("Income Group")
plt.ylabel("Hours per Week")
plt.tight_layout()
# plt.savefig("box_hours_income.png")
# plt.close()
plt.show()

df['occupation'].value_counts().plot(kind='bar')
plt.title("Count of Occupations")
plt.xlabel("Occupation")
plt.ylabel("Number of People")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
# plt.savefig("bar_occupation_counts.png")
# plt.close()
plt.show()