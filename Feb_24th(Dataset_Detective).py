import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())

numeric_cols = df.select_dtypes(include='number')
highest_avg_col = numeric_cols.mean().idxmax()
print("Highest Avg Column:", highest_avg_col)

print("Missing Values:")
print(df.isnull().sum())
