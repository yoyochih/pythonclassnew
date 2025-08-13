import pandas as pd

df = pd.read_csv("scores.csv")
df["total"] = df[["math","physics","english"]].sum(axis=1)
print(df)

print("各科平均:")
print(df[["math","physics","english"]].mean())