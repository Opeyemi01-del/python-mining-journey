import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("new_data.csv")

print(df.info())
print(df.isna().sum())
print(df.describe())

df = df.dropna()

filtered = df[df["count"]>=50] 
summary = filtered.groupby("min")["count"].mean()

print(summary)

accepted = df[(df["count"] > 0) | (df["min"] < 68)]
print(accepted)


accepted_grade = df["grade"].isin(["A"])
print(accepted_grade)


accepted_grade = df["grade"].isin(["B"])
result = df[accepted_grade & (df["count"] > 0)]
print(result)

result = df.groupby("count")[["mean","min","max"]].agg(["mean", "sum"])
print(result)

result = result.sort_values("count", ascending=False)
result.to_csv("count_summary.csv")


summary = pd.read_csv("count_summary.csv")
print(summary)

df["group_mean"] = df.groupby("count")["mean"].transform("mean")
df["above_group_mean"] = df["mean"] > df["group_mean"]

print(df)

ranking = df.groupby("count")["mean"].rank()
print(ranking)


df["mean_rank"] = df.groupby("count")["mean"].rank(ascending=False, method="dense")
print(df)

top_rows = df[df["mean_rank"] <= 3].sort_values(
    "mean",
    ascending=False
)
print(top_rows)

ax = df.plot(
    x="grade",
    y="mean",
    kind="bar",
    title="Mean by Grade",
    legend=False
)

ax.set_xlabel("Grade")
ax.set_ylabel("Mean")
plt.tight_layout()

plt.savefig("mean_by_grade.png", dpi=150, bbox_inches="tight")
plt.show()



cutoff = df["mean"].mean()

ax = df.plot(
    x = "grade",
    y= "mean",
    kind="bar",
    title="Mean by Grade",
    legend=False
)

ax.axhline(
    y=cutoff,
    color="red",
    linestyle="--",
    linewidth=1.5,
    label=f"Mean cutoff: {cutoff:.2f}"
)

ax.bar_label(ax.containers[0],
             fmt="%.1f",
             padding=3
)

ax.set_xlabel("Grade")
ax.set_ylabel("Mean")

plt.tight_layout()
plt.savefig("mean_by_grade.png", dpi=150, bbox_inches="tight")
plt.show()
print(f"Mean cutoff: {cutoff:.2f}")