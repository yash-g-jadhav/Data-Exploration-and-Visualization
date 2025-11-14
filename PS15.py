import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

df = pd.read_csv("nba_player_stats.csv")

features = ['FGA', '3PA', 'FT', 'AST', 'TRB', 'TOV', 'USG%', 'Age']
target = 'PTS'

df = df.dropna(subset=features + [target])
X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"RMSE (Root Mean Squared Error): {rmse:.2f}")
print(f"MAE  (Mean Absolute Error):     {mae:.2f}")
print(f"R²   (R-squared):               {r2:.3f}")

residuals = y_test - y_pred
plt.scatter(y_pred, residuals, alpha=0.7, color='blue')
plt.axhline(0, color='red', linestyle='--')
plt.title("Residuals vs Predicted Points")
plt.xlabel("Predicted Points")
plt.ylabel("Residuals (Actual - Predicted)")
plt.tight_layout()
plt.show()

plt.scatter(y_test, y_pred, alpha=0.7, color='green')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
plt.title("Predicted vs Actual Points")
plt.xlabel("Actual Points")
plt.ylabel("Predicted Points")
plt.tight_layout()
plt.show()
