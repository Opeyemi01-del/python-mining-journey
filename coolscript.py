import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("new_data.csv")
df = df.dropna()

# summarize mean, minimum, and maximum by count
summary = df.groupby("count").agg(
    mean_mean=("mean", "mean"),
    mean_sum=("mean", "sum"),
    min_mean=("min", "mean"),
    max_mean=("max", "mean")
)

summary.to_csv("count_summary.csv")
print(summary)

#add transformed values and ranks
df["group_mean"] = df.groupby("count")["mean"].transform("mean")
df["above_group_mean"] = df["mean"] > df["group_mean"]
df["mean_rank"] = df.groupby("count")["mean"].rank(
    ascending=False,
    method="dense"
)

print(df)


# get rows ranked from 1 to 3
top_rows = df[df["mean_rank"] <= 3].sort_values(
    "mean",
    ascending=False
)
print(top_rows)


#draw one chart
cutoff = df["mean"].mean()

ax = df.plot(
    x="grade",
    y="mean",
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

ax.bar_label(
    ax.containers[0],
    fmt="%.1f",
    padding=3
)

ax.set_xlabel("Grade")
ax.set_ylabel("Mean")
ax.legend()

plt.tight_layout()
plt.savefig("mean_by_grade.png", dpi=150, bbox_inches="tight")
plt.show()

print(f"Mean cutoff: {cutoff:.2f}")

interpretation = (
    f"The highest mean is {df['mean'].max():.1f},"
    f"the lowest is {df['mean'].min():.1f},"
    f"and the overall mean cutoff is {cutoff:.2f}."
)

print(interpretation)

with open("chart_interpretation.txt", "w") as report:
   killed_report = report.write(interpretation)
print(killed_report)

with open("chart_interpretation.txt", "r") as report:
    saved_text = report.read()

print(saved_text)

top_rows.to_csv("top_rows.csv", index=False)
df.to_csv("mean_by_grade.csv", index=False)