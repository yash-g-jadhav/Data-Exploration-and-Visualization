import numpy as np
import pandas as pd

df = pd.read_csv("nba_player_stats.csv")

print("Summary statistics: ")
print(df.describe())

# df = df.dropna(axis=1, how='all')

print(df.columns)

performance=['G', 'GS', 'MP',
       'PER', 'TS%', '3PAr', 'FTr', 'ORB%', 'DRB%', 'TRB%', 'AST%', 'STL%',
       'BLK%', 'TOV%', 'USG%', 'blanl', 'OWS', 'DWS', 'WS', 'WS/48', 'blank2',
       'OBPM', 'DBPM', 'BPM', 'VORP', 'FG', 'FGA', 'FG%', '3P', '3PA', '3P%',
       '2P', '2PA', '2P%', 'eFG%', 'FT', 'FTA', 'FT%', 'ORB', 'DRB', 'TRB',
       'AST', 'STL', 'BLK', 'TOV', 'PF', 'PTS']

def outliers(series):
    Q1=series.quantile(0.25)
    Q3=series.quantile(0.75)
    IQR=Q3-Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    capped=np.where(series>upper,upper,np.where(series<lower,lower,series))
    return capped, lower, upper
    # before = len(df)
    # df = df[(df[series] >= lower) & (df[series] <= upper)]
    # removed = before - len(df)

    # return df

for col in performance:
    df[col], lower, upper = outliers(df[col])
    original_outliers = ((df[col] < df[col].quantile(0.25) - 1.5 * (df[col].quantile(0.75) - df[col].quantile(0.25))) |
                             (df[col] > df[col].quantile(0.75) + 1.5 * (df[col].quantile(0.75) - df[col].quantile(0.25)))).sum()
    print(original_outliers)
    # df=outliers(df, col)

top10=df.sort_values(by='Age',ascending=False).head(10)
print(top10)