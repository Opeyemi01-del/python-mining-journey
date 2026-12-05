import pandas as pd

df = pd.read_csv("new_data.csv")

print(df.info())
print(df.isna().sum())
print(df.describe())

df = df.dropna()

filtered = df[df["count"]>=50] 
summary = filtered.groupby("min")["count"].mean()

print(summary)

accepted = df[(df["count"] > 0) & (df["min"] < 68)]
print(accepted)