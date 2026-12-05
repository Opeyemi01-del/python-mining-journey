import pandas as pd

df = pd.DataFrame({
    "name": ["Asha", "Bola", "kenny"],
    "score": [72,45,88]
})

print(df["score"] > 50)
print((df["score"] > 50).sum())

passed = df[df["score"] > 50]
print(passed)

df["passed"] = df["score"] >= 50
print(df)